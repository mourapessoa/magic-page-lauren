"""Inspect trusted self-contained HTML snapshots offline, using a Playwright browser."""
import argparse
from base64 import b64encode
import json
from pathlib import Path
import sys

VIEWPORTS = [(320, 640), (375, 812), (430, 932), (768, 1024),
             (1024, 768), (1440, 900), (1920, 1080)]
LIMIT = 2 * 1024 * 1024
CSP = """<!doctype html><meta http-equiv="Content-Security-Policy"
content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; font-src data:; base-uri 'none'; form-action 'none'">"""
PROBE = """() => {
  const el = document.querySelector('section > .sample');
  if (!el) return false;
  const style = getComputedStyle(el);
  return style.getPropertyValue('--gap').trim() === '17px' && style.paddingLeft === '17px';
}"""
MEASURE = """() => {
  const root = document.documentElement;
  const nodes = [...document.querySelectorAll('main,header,nav,section,h1,h2,p,table,th,td,button,input,select,textarea,dialog,[role],[data-qa]')];
  return {
    viewport: [innerWidth, innerHeight],
    page_overflow: Math.max(0,root.scrollWidth-root.clientWidth),
    omitted_nodes: Math.max(0,nodes.length-300),
    external_or_script: document.querySelectorAll('script,iframe,link[rel=stylesheet],img:not([src^="data:"])').length,
    nodes: nodes.slice(0,300).map((el, index) => {
      const box = el.getBoundingClientRect(), s = getComputedStyle(el);
      return {
        index, tag: el.localName, id: el.id, role: el.getAttribute('role'),
        rect: [box.x,box.y,box.width,box.height].map(Math.round),
        font: s.fontSize, weight: s.fontWeight, color: s.color,
        overflow: s.overflowX, excess: Math.max(0,el.scrollWidth-el.clientWidth),
        outside: box.left < -1 || box.right > root.clientWidth+1,
        label_hint: !!(el.labels?.length || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby')),
        large_button_candidate: el.localName === 'button' && innerWidth >= 1024 &&
          box.width > 0.8 * el.parentElement.clientWidth && box.width >= 360
      };
    })
  };
}"""
DIFF = """async images => {
  const data = [];
  for (const encoded of images) {
    const image = new Image();
    image.src = 'data:image/png;base64,' + encoded;
    await image.decode();
    const canvas = document.createElement('canvas');
    canvas.width = image.naturalWidth;
    canvas.height = image.naturalHeight;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(image,0,0);
    data.push(ctx.getImageData(0,0,canvas.width,canvas.height).data);
  }
  if (data[0].length !== data[1].length) throw Error('Mismatched frames');
  let changed = 0;
  for (let i = 0; i < data[0].length; i += 4) {
    if (data[0][i] !== data[1][i] || data[0][i+1] !== data[1][i+1] ||
        data[0][i+2] !== data[1][i+2] || data[0][i+3] !== data[1][i+3]) changed++;
  }
  return changed;
}"""


def snapshot(path):
    if path.is_symlink() or not path.is_file() or path.suffix.lower() not in {".html", ".htm"}:
        raise ValueError("Input must be a regular, unlinked HTML file")
    with path.open("rb") as stream:
        raw = stream.read(LIMIT + 1)
    if len(raw) > LIMIT or not raw.strip():
        raise ValueError("Expected nonempty UTF-8 HTML up to 2 MiB")
    return raw.decode("utf-8-sig")


def render(browser, sources, output):
    # Keep page scripts blocked. Only the constant probes above run in the browser.
    report = {"engine": "Playwright", "browser": browser.browser_type.name,
              "version": browser.version, "status": "partial",
              "scope": "Offline viewport frames only. Inspect images and test live interactions separately.",
              "issues": [], "frames": []}
    context = browser.new_context(offline=True, service_workers="block", device_scale_factor=1,
                                  reduced_motion="reduce", locale="en-US", timezone_id="UTC")
    context.set_default_timeout(10000)
    context.route("**/*", lambda route: route.abort())
    try:
        page = context.new_page()
        page.set_content(CSP + '<style>.sample { --gap:17px; padding:var(--gap) }</style>'
                         '<section><div class="sample"></div></section>')
        if not page.evaluate(PROBE):
            raise ValueError("Selector, custom property or computed style probe failed")
        report["css_probe"] = "passed"
        page.close()
        for width, height in VIEWPORTS:
            frames = {}
            images = []
            for phase, html in sources.items():
                page = context.new_page()
                try:
                    page.set_viewport_size({"width": width, "height": height})
                    page.set_content(CSP + html, wait_until="load")
                    page.evaluate("document.fonts.ready.then(() => true)")
                    page.add_style_tag(content="*,*::before,*::after{animation:none!important;transition:none!important}")
                    info = page.evaluate(MEASURE)
                    if info["viewport"] != [width, height]:
                        raise ValueError(f"Viewport mismatch at {width}")
                    if info["omitted_nodes"] or info["external_or_script"]:
                        report["issues"].append(f"{phase} {width}: inspect omitted nodes or blocked resources/scripts")
                    image = page.screenshot(animations="disabled", caret="hide", scale="css")
                    info["image"] = f"{phase}-{width}x{height}.png"
                    with (output / info["image"]).open("xb") as stream:
                        stream.write(image)
                    frames[phase] = info
                    images.append(b64encode(image).decode("ascii"))
                finally:
                    page.close()
            if len(images) == 2:
                compare = context.new_page()
                try:
                    compare.set_content(CSP)
                    frames["changed_pixels"] = compare.evaluate(DIFF, images)
                finally:
                    compare.close()
            report["frames"].append(frames)
    finally:
        context.close()
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("--after", type=Path)
    parser.add_argument("--output", type=Path, required=True, help="New directory under current directory")
    parser.add_argument("--browser", choices=("chromium", "firefox", "webkit"), default="chromium")
    args = parser.parse_args()
    try:
        sources = {"before": snapshot(args.before)}
        if args.after:
            sources["after"] = snapshot(args.after)
        output = args.output
        if output.parent.resolve(strict=True) != Path.cwd() or output.exists() or output.is_symlink():
            raise ValueError("Output must be a new direct child of the working directory")
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            with getattr(pw, args.browser).launch(headless=True, timeout=20000) as browser:
                output.mkdir(mode=0o700)
                report = render(browser, sources, output)
        with (output / "report.json").open("x", encoding="utf-8") as stream:
            json.dump(report, stream, indent=2)
    except Exception as exc:
        print(json.dumps({"status": "partial", "capability": "Playwright snapshot inspection",
                          "engine": args.browser, "error": f"{type(exc).__name__}: {str(exc)[:500]}",
                          "impact": "No complete comparison. Discard any incomplete frames.",
                          "remaining": "Review supplied screenshots and source. Retry with a working browser."}),
              file=sys.stderr)
        return 2
    print(json.dumps({"frames": len(report["frames"]), "report": str(output / "report.json"),
                      "scope": report["scope"], "issues": report["issues"]}))
    return 2 if report["issues"] else 0


if __name__ == "__main__":
    sys.exit(main())
