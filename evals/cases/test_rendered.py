"""Real browser checks on bundled synthetic fixtures. No consumer project is loaded."""
import os
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "evals/fixtures"
sys.path.insert(0, str(ROOT / ".agents/skills/magic-page-lauren/scripts"))
import visual


@unittest.skipUnless(os.environ.get("LAUREN_BROWSER"), "Set LAUREN_BROWSER to run rendered cases")
class Rendered(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from playwright.sync_api import sync_playwright
        engine = os.environ["LAUREN_BROWSER"]
        if engine not in {"chromium", "firefox", "webkit"}:
            raise ValueError("Invalid browser")
        runtime = cls.enterClassContext(sync_playwright())
        cls.browser = cls.enterClassContext(getattr(runtime, engine).launch())
        cls.out = Path(cls.enterClassContext(tempfile.TemporaryDirectory()))
        cls.sources = {phase: visual.snapshot(FIXTURES / f"{phase}.html") for phase in ("before", "after")}
        cls.report = visual.render(cls.browser, cls.sources, cls.out)
        cls.frames = {f["before"]["viewport"][0]: f for f in cls.report["frames"]}
        cls.narrow = cls.frames[320]
        cls.wide = cls.frames[1440]

    def open_page(self, phase, width=375, touch=False):
        context = self.browser.new_context(viewport={"width": width, "height": 812},
                                           has_touch=touch, offline=True, service_workers="block")
        self.addCleanup(context.close)
        context.route("**/*", lambda route: route.abort())
        context.set_default_timeout(5000)
        page = context.new_page()
        if phase == "account":
            page.set_content((FIXTURES / "account.html").read_text(encoding="utf-8"))
        else:
            page.set_content(visual.CSP + self.sources[phase])
        return page

    @staticmethod
    def node(frame, phase, name):
        return next(n for n in frame[phase]["nodes"] if n["id"] == name)

    def test_01_broken_mobile_dashboard(self):
        self.assertEqual(self.report["css_probe"], "passed")
        self.assertFalse(self.report["issues"])
        self.assertEqual(len(self.frames), 7)
        for width, height in visual.VIEWPORTS:
            frame = self.frames[width]
            self.assertGreater(frame["changed_pixels"], 0)
            self.assertLessEqual(frame["changed_pixels"], width * height)
            for phase in ("before", "after"):
                self.assertEqual(frame[phase]["viewport"], [width, height])
                self.assertGreater((self.out / frame[phase]["image"]).stat().st_size, 200)
            if width <= 430:
                self.assertGreater(frame["before"]["page_overflow"], 0)
            self.assertEqual(frame["after"]["page_overflow"], 0)

    def test_02_oversized_desktop_button(self):
        self.assertTrue(self.node(self.wide, "before", "apply")["large_button_candidate"])
        self.assertFalse(self.node(self.wide, "after", "apply")["large_button_candidate"])

    def test_03_financial_table(self):
        self.assertTrue(self.node(self.narrow, "before", "ledger")["outside"])
        region = self.node(self.narrow, "after", "region")
        self.assertEqual(region["overflow"], "auto")
        self.assertGreater(region["excess"], 0)
        page = self.open_page("after", 320)
        wrapper = page.get_by_role("region", name="Outstanding balance")
        wrapper.focus()
        wrapper.evaluate("el => el.scrollLeft = el.scrollWidth")
        bounds = page.get_by_role("cell", name="€1,840.30").bounding_box()
        self.assertLessEqual(bounds["x"] + bounds["width"], 320)
        self.assertTrue(page.get_by_role("rowheader", name="DE-279").count())

    def test_04_redundant_cards(self):
        before, after = self.open_page("before"), self.open_page("after")
        self.assertEqual(before.get_by_text("Overdue · €1,840.30", exact=True).count(), 2)
        self.assertEqual(after.locator("header").inner_text().count("€1,840.30"), 1)
        self.assertIn("€1,840.30", after.locator("tbody").inner_text())

    def test_05_inconsistent_tokens(self):
        for phase in ("before", "after"):
            page = self.open_page(phase)
            tokens = page.evaluate("""() => {
              const style = getComputedStyle(document.documentElement);
              return ['--accent','--brand'].map(name => style.getPropertyValue(name).trim());
            }""")
            self.assertEqual(bool(tokens[0]), phase == "before")
            self.assertEqual(tokens[1], "#06554f")
            color = page.get_by_role("button").evaluate("el => getComputedStyle(el).backgroundColor")
            self.assertEqual(color == "rgb(6, 85, 79)", phase == "after")

    def test_06_missing_component_states(self):
        for phase in ("before", "after"):
            page = self.open_page(phase, 1440)
            page.keyboard.press("Tab")
            page.keyboard.press("Tab")
            button = page.get_by_role("button")
            self.assertTrue(button.evaluate("el => el === document.activeElement"))
            outline = button.evaluate("el => getComputedStyle(el).outlineStyle")
            self.assertEqual(outline == "none", phase == "before")
            color = button.evaluate("el => getComputedStyle(el).backgroundColor")
            button.hover()
            self.assertEqual(color == button.evaluate("el => getComputedStyle(el).backgroundColor"),
                             phase == "before")

    def test_07_inaccessible_form(self):
        self.assertFalse(self.node(self.narrow, "before", "account")["label_hint"])
        self.assertTrue(self.node(self.narrow, "after", "account")["label_hint"])
        self.assertEqual(self.open_page("after").get_by_label("Account").count(), 1)

    def test_08_flat_typography(self):
        for phase in ("before", "after"):
            title = self.node(self.narrow, phase, "title")
            sub = self.node(self.narrow, phase, "subtitle")
            self.assertEqual(title["font"] == sub["font"], phase == "before")

    def test_09_generic_hero_signals(self):
        before = self.open_page("before").locator("header")
        after = self.open_page("after").locator("header")
        self.assertIn("Unlock your potential", before.inner_text())
        self.assertIn("gradient", before.evaluate("el => getComputedStyle(el).backgroundImage"))
        self.assertIn("Overdue invoices", after.inner_text())
        self.assertIn("€1,840.30", after.inner_text())

    def test_10_loading_empty_failure_and_recovery(self):
        self.assertEqual(self.open_page("before").get_by_role("status").count(), 0)
        page = self.open_page("account")
        page.evaluate("""() => document.querySelector('form').addEventListener('submit', () => {
            window.pendingState = [document.querySelector('button').disabled,
                                   document.querySelector('[role=status]').textContent];
        })""")
        search, status = page.get_by_role("button", name="Search"), page.get_by_role("status")
        for query, expected in (("unknown", "No match"), ("offline", "Reconnect"), ("DE-279", "1 invoice")):
            page.get_by_label("Invoice", exact=True).fill(query)
            search.press("Enter")
            self.assertEqual(page.evaluate("window.pendingState"), [True, "Searching invoices…"])
            page.wait_for_function("() => !document.querySelector('button').disabled")
            self.assertIn(expected, status.inner_text())
            self.assertTrue(search.is_enabled())
            self.assertEqual(page.get_by_role("textbox").input_value(), query)

    def test_11_misplaced_dialog_and_touch(self):
        self.assertTrue(self.node(self.narrow, "before", "modal")["outside"])
        for width in (320, 1440):
            page = self.open_page("account", width, touch=width == 320)
            page.get_by_role("textbox").fill("DE-279")
            for name in ("Search", "Review DE-279"):
                button = page.get_by_role("button", name=name)
                button.tap() if width == 320 else button.click()
            dialog = page.get_by_role("dialog", name="DE-279")
            box = dialog.bounding_box()
            self.assertGreaterEqual(box["x"], 0)
            self.assertLessEqual(box["x"] + box["width"], width)
            self.assertLessEqual(box["y"] + box["height"], 812)
            page.keyboard.press("Escape")
            self.assertFalse(dialog.is_visible())
            self.assertTrue(button.evaluate("el => el === document.activeElement"))

    def test_12_localized_content(self):
        self.assertGreater(self.node(self.narrow, "before", "locale")["excess"], 0)
        for frame in self.frames.values():
            self.assertEqual(self.node(frame, "after", "locale")["excess"], 0)

    def test_15_preserve_system_and_data(self):
        for phase in ("before", "after"):
            page = self.open_page(phase)
            tokens = page.evaluate("""() => ['--ink','--line','--brand','--space']
              .map(name => getComputedStyle(document.documentElement).getPropertyValue(name).trim())""")
            self.assertEqual(tokens, ["#16283b", "#cad5dc", "#06554f", "16px"])
            self.assertEqual(page.locator("tbody tr > *").all_text_contents(),
                             ["DE-279", "Nordlicht Maschinenbau", "12 Jan", "€1,840.30"])

    def test_stable_frame_and_blocked_inline_script(self):
        html = "<p>Static</p><script>document.body.remove()</script>"
        page = self.open_page("after")
        page.set_content(visual.CSP + html)
        self.assertEqual(page.locator("p").inner_text(), "Static")
        from base64 import b64encode
        png = b64encode(page.screenshot()).decode("ascii")
        self.assertEqual(page.evaluate(visual.DIFF, [png, png]), 0)
