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

    def dashboard(self, width=1366, height=768, touch=False):
        context = self.browser.new_context(viewport={"width": width, "height": height},
                                           has_touch=touch, offline=True, service_workers="block",
                                           reduced_motion="reduce", locale="pt-BR")
        self.addCleanup(context.close)
        context.route("**/*", lambda route: route.abort())
        context.set_default_timeout(5000)
        page = context.new_page()
        path = ROOT / ".agents/skills/magic-page-lauren/assets/dashboard.html"
        page.set_content(path.read_text(encoding="utf-8"))
        return page

    @staticmethod
    def measure_dashboard(page):
        return {**page.evaluate(visual.MEASURE), "rows_in_view": page.evaluate(visual.ROWS_IN_VIEW)}

    def test_16_dashboard_structure_and_controls(self):
        page = self.dashboard()
        override = page.add_style_tag(content=(FIXTURES / "dashboard-before.css").read_text())
        before = self.measure_dashboard(page)
        initial_data = page.locator("#channels").inner_text()
        self.assertEqual(before["rows_in_view"], 0)
        self.assertGreater(page.locator(".detail").bounding_box()["y"], 768)
        override.evaluate("style => style.remove()")
        after = self.measure_dashboard(page)
        self.assertEqual(after["rows_in_view"], 5)
        self.assertEqual(page.locator("#channels").inner_text(), initial_data)
        report = visual.dashboard_comparison(before, after)
        self.assertFalse(report["review"])
        for phase in ("before", "after"):
            actions = [a for a in report[phase]["actions"] if a["id"] in {"filters", "export"}]
            self.assertEqual([a["id"] for a in actions], ["filters", "export"])
            self.assertTrue(all(a["review"] == (phase == "before") for a in actions))

        for width, height in [*visual.VIEWPORTS, (1280, 720), visual.LAPTOP]:
            with self.subTest(width=width):
                page.set_viewport_size({"width": width, "height": height})
                info = self.measure_dashboard(page)
                self.assertEqual(info["page_overflow"], 0)
                self.assertFalse(info["omitted_nodes"])
                self.assertEqual(page.locator("#channels tr").count(), 5)
                for button in (n for n in info["nodes"] if n["id"] in {"filters", "export"}):
                    self.assertEqual(button["excess"], 0)
                    self.assertFalse(button["large_button_candidate"])
                    if width <= 430:
                        self.assertGreaterEqual(button["rect"][3], 44)
                    if width >= 1024:
                        self.assertLessEqual(button["rect"][3], 40)
                        self.assertLess(button["rect"][2], 180)
                if width >= 1024:
                    self.assertGreaterEqual(info["rows_in_view"], 2)
                    self.assertLess(page.locator("#trend").bounding_box()["y"], height / 2)

    def test_dashboard_detects_cosmetic_only_change_and_large_actions(self):
        page = self.open_page("after", 1366)
        page.set_content(visual.CSP + """
          <div style="width:210px"><input type="submit" style="width:100%"></div>
          <a role="button" style="display:block;height:60px;width:120px">Filter</a>
          <button hidden style="width:500px">Hidden</button>
          <div style="height:1px;overflow:hidden"><table><tbody><tr><td>Clipped</td></tr></tbody></table></div>""")
        old = self.measure_dashboard(page)
        page.add_style_tag(content="body{background:#fafafa}")
        new = self.measure_dashboard(page)
        comparison = visual.dashboard_comparison(old, new)
        self.assertEqual(comparison["after"]["rows_in_view"], 0)
        self.assertEqual(len(comparison["after"]["actions"]), 2)
        self.assertTrue(all(a["review"] for a in comparison["after"]["actions"]))
        self.assertIn("Sampled layout unchanged", comparison["review"])
        self.assertIn("Review large desktop actions", comparison["review"])

    def test_dashboard_lost_actions_and_rows_need_review(self):
        page = self.open_page("after", 1366)
        page.set_content(visual.CSP + "<main>Orders<button>Export</button>"
                         "<table><tbody><tr><td>BR-321</td></tr></tbody></table></main>")
        initial = self.measure_dashboard(page)
        page.add_style_tag(content="table,button{display:none}")
        result = visual.dashboard_comparison(initial, self.measure_dashboard(page))
        self.assertIn("All sampled actions disappeared", result["review"])
        self.assertIn("No complete table rows remain in view", result["review"])

    def test_dashboard_filters_keyboard_and_csv(self):
        page = self.dashboard()
        trigger = page.get_by_role("button", name="Filtros")
        revenue = page.locator("#metrics dd").first
        initial = revenue.inner_text()
        trigger.press("Enter")
        page.get_by_label("Região", exact=True).select_option(label="Sul")
        page.keyboard.press("Escape")
        self.assertEqual(revenue.inner_text(), initial)
        self.assertTrue(trigger.evaluate("el => el === document.activeElement"))
        trigger.click()
        self.assertEqual(page.locator("#region").input_value(), "")
        page.locator("#region").select_option(label="Sul")
        page.locator("#period").select_option("1")
        page.get_by_role("button", name="Aplicar").click()
        self.assertIn("Sul", page.locator("#scope").inner_text())
        self.assertNotEqual(revenue.inner_text(), initial)
        self.assertEqual(page.locator("#monthly tr").count(), 6)
        self.assertEqual(page.locator("#trend circle").count(), 6)
        self.assertEqual(page.locator("#ranking li").count(), 5)
        self.assertEqual(page.locator("#rank-unit").inner_text(), "R$ mil por canal")
        rows = page.locator(".detail tr").evaluate_all("rows => rows.map(r => [...r.cells].map(c => c.textContent))")
        def amount(value):
            return int(value.replace("R$ ", "").replace(".", ""))

        total = sum(amount(row[1]) for row in rows[1:])
        self.assertEqual(total, amount(revenue.inner_text().splitlines()[0]))
        self.assertEqual(total, sum(amount(s) for s in page.locator("#monthly td:first-of-type").all_text_contents()))
        with page.expect_download() as download:
            page.get_by_role("button", name="Exportar CSV").click()
        self.assertEqual(download.value.suggested_filename, "vendas-1-Sul.csv")
        csv = download.value.path().read_text(encoding="utf-8-sig").splitlines()
        self.assertEqual(csv, [";".join(row) for row in rows])
        trigger.click()
        page.get_by_role("button", name="Limpar").click()
        page.get_by_role("button", name="Aplicar").click()
        self.assertEqual(revenue.inner_text(), initial)

    def test_dashboard_touch_and_local_scroll(self):
        page = self.dashboard(320, 640, touch=True)
        page.get_by_role("button", name="Filtros").tap()
        dialog = page.get_by_role("dialog").bounding_box()
        self.assertLessEqual(dialog["x"] + dialog["width"], 320)
        self.assertLessEqual(dialog["y"] + dialog["height"], 640)
        page.get_by_role("button", name="Cancelar").tap()
        self.assertFalse(page.get_by_role("dialog").is_visible())
        page.locator(".scroll").evaluate("el => el.scrollLeft = el.scrollWidth")
        box = page.locator("#channels td").last.bounding_box()
        self.assertLessEqual(box["x"] + box["width"], 320)
        self.assertGreaterEqual(page.locator("#channels th").first.bounding_box()["x"], 0)

    def test_17_dashboard_insights_follow_the_selected_period_and_region(self):
        page = self.dashboard()
        self.assertIn("1,8% acima", page.locator("#headline").inner_text())
        self.assertIn("5 de 12 meses", page.locator("#trend-title").inner_text())
        self.assertIn("2 de 5 canais", page.locator("#detail-title").inner_text())
        self.assertEqual(page.locator("footer time").get_attribute("datetime"), "2025-12-31")
        page.get_by_role("button", name="Filtros").click()
        page.get_by_label("Período", exact=True).select_option("1")
        page.get_by_role("button", name="Aplicar").click()
        period_total = page.locator("#metrics").inner_text()
        self.assertIn("abaixo", page.locator("#headline").inner_text())
        page.get_by_role("button", name="Sul", exact=True).press("Enter")
        self.assertEqual(page.locator("#filter-label").inner_text(), "Filtros (2)")
        self.assertIn("1º semestre de 2025 · Sul", page.locator("#scope").inner_text())
        self.assertNotEqual(page.locator("#metrics").inner_text(), period_total)
        rows = page.locator("#channels tr").evaluate_all(
            "rs => rs.map(r => Array.from(r.cells, c => c.textContent))")

        def reais(value):
            return int(value.split()[-1].replace(".", ""))

        revenue = sum(reais(row[1]) for row in rows)
        goal = sum(reais(row[2]) for row in rows)
        gap = f"{100 * (goal-revenue) / goal:.1f}".replace(".", ",")
        self.assertIn(gap + "% abaixo", page.locator("#headline").inner_text())
        leader = max(rows, key=lambda row: reais(row[1]))
        share = f"{100 * reais(leader[1]) / revenue:.1f}".replace(".", ",")
        self.assertIn(leader[0], page.locator("#ranking-title").inner_text())
        self.assertIn(share + "%", page.locator("#ranking-title").inner_text())
        missed = sum(reais(row[1]) < reais(row[2]) for row in rows)
        self.assertIn(f"{missed} de 5 canais", page.locator("#detail-title").inner_text())
        monthly = page.locator("#monthly tr").evaluate_all(
            "rs => rs.map(r => Array.from(r.cells, c => c.textContent))")
        reached = sum(reais(row[1]) >= reais(row[2]) for row in monthly)
        self.assertIn(f"{reached} de 6 meses", page.locator("#trend-title").inner_text())
        self.assertEqual(page.evaluate("document.activeElement.id"), "back")
        page.keyboard.press("Enter")
        self.assertEqual(page.evaluate("document.activeElement.textContent"), "Sul")
        self.assertEqual(page.locator("#metrics").inner_text(), period_total)
        self.assertEqual(page.locator("#filter-label").inner_text(), "Filtros (1)")
        self.assertIn("1º semestre de 2025 · Todas as regiões", page.locator("#scope").inner_text())

    def test_dashboard_region_drill_by_touch(self):
        page = self.dashboard(320, 640, touch=True)
        region = page.get_by_role("button", name="Centro-Oeste", exact=True)
        self.assertGreaterEqual(region.bounding_box()["height"], 44)
        region.tap()
        self.assertIn("Centro-Oeste", page.locator("#scope").inner_text())
        self.assertEqual(self.measure_dashboard(page)["page_overflow"], 0)
        page.get_by_role("button", name="Todas as regiões").tap()
        self.assertEqual(page.locator("#ranking button").count(), 5)
        self.assertEqual(page.locator("#filter-label").inner_text(), "Filtros")
