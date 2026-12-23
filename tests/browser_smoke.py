import json
import socket
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765"
OUT = Path("/tmp")


def assert_text(locator, expected):
    text = locator.inner_text()
    assert expected in text, f"Expected {expected!r} in {text!r}"


def wait_for_server():
    for _ in range(60):
        try:
            with socket.create_connection(("127.0.0.1", 8765), timeout=0.2):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError("Static test server did not become ready on port 8765")


def run():
    wait_for_server()
    report = {}
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
        console_errors = []
        page_errors = []
        failed_requests = []
        page.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)
        page.on("pageerror", lambda error: page_errors.append(str(error)))
        page.on("requestfailed", lambda request: failed_requests.append(request.url))

        page.goto(BASE, wait_until="networkidle")
        assert_text(page.locator("#metric-studies"), "135")
        assert_text(page.locator("#metric-assignments"), "444")
        assert page.locator("#paper-list .paper-row").count() == 12
        page.screenshot(path=str(OUT / "survey-desktop-overview.png"), full_page=False)

        search = page.locator("#global-search")
        search.fill("ChatScene")
        page.wait_for_timeout(150)
        assert page.locator("#paper-list .paper-row").count() == 1
        assert_text(page.locator("#results-count"), "1 study")
        page.locator(".paper-title-button").click()
        assert page.locator("#paper-dialog").evaluate("dialog => dialog.open")
        assert_text(page.locator("#dialog-title"), "ChatScene")
        assert_text(page.locator("#dialog-content"), "Curated classification paths")
        assert_text(page.locator("#dialog-content"), "Models & citation impact")
        page.screenshot(path=str(OUT / "survey-paper-dialog.png"), full_page=False)
        page.locator("#dialog-close").click()
        assert not page.locator("#paper-dialog").evaluate("dialog => dialog.open")
        assert page.locator(".paper-title-button").evaluate("button => button === document.activeElement")

        page.locator("#reset-filters").click()
        page.locator("#domain-filter").select_option("ADS")
        page.locator("#rq-filter").select_option("RQ2")
        page.locator("#family-filter").select_option("Prompt Engineering")
        page.locator("#year-filter").select_option("2024")
        page.wait_for_timeout(150)
        filtered_count = page.locator("#paper-list .paper-row").count()
        assert 0 < filtered_count <= 12
        assert_text(page.locator("#results-count"), "studies")
        for byline in page.locator(".paper-byline").all_inner_texts():
            assert "2024" in byline, byline
        with page.expect_download() as download_info:
            page.locator("#export-filtered").click()
        download = download_info.value
        download_path = OUT / "survey-filtered-export.csv"
        download.save_as(str(download_path))
        exported_lines = download_path.read_text(encoding="utf-8-sig").splitlines()
        assert exported_lines[0].startswith("id,title,year")
        assert len(exported_lines) > 1
        report["filtered_export_rows"] = len(exported_lines) - 1

        page.locator("#reset-filters").click()
        page.locator("#model-family-filter").select_option("LLM")
        page.wait_for_timeout(150)
        assert page.locator("#paper-list .paper-row").count() > 0
        page.locator("#reset-filters").click()
        assert page.locator("#resources-panel").inner_text().find("Platforms & datasets") >= 0
        page.locator("#paper-list .row-select span").first.click()
        assert page.locator("#selection-bar").is_visible()
        with page.expect_download() as selected_download:
            page.locator("#export-selected").click()
        selected_download.value.save_as(str(OUT / "survey-selected-export.csv"))
        page.locator("#clear-selection").click()
        assert not page.locator("#selection-bar").is_visible()
        page.locator("#save-view").click()
        assert page.locator(".view-chip").count() == 1
        page.locator(".view-apply").first.click()
        page.locator(".view-delete").first.click()
        page.locator(".toast-action").click()
        assert page.locator(".view-chip").count() == 1
        page.locator(".view-delete").first.click()
        assert page.locator(".view-chip").count() == 0
        page.locator("#sort-filter").select_option("citations")
        page.wait_for_timeout(150)
        assert page.locator("#paper-list .paper-row").count() == 12
        page.locator("#sort-filter").select_option("year-desc")
        page.locator("#pagination [data-page='2']").first.click()
        assert_text(page.locator("#results-count"), "page 2")
        page.locator("#theme-toggle").click()
        assert page.locator("html").get_attribute("data-theme") == "dark"
        page.locator("#overview").scroll_into_view_if_needed()
        page.screenshot(path=str(OUT / "survey-desktop-dark.png"), full_page=False)
        page.keyboard.press("ControlOrMeta+K")
        assert page.locator("#global-search").evaluate("input => input === document.activeElement")

        page.locator("#figures").scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        broken_images = page.locator("img").evaluate_all("images => images.filter(image => image.src && (!image.complete || image.naturalWidth === 0)).map(image => image.src)")
        assert not broken_images, broken_images
        page.locator(".figure-open").first.click()
        assert page.locator("#figure-dialog").evaluate("dialog => dialog.open")
        assert page.locator("#fig-dl-svg").get_attribute("href").endswith(".svg")
        assert page.locator("#figure-preview").get_attribute("src").endswith(".svg")
        page.locator("#figure-close").click()
        assert not page.locator("#figure-dialog").evaluate("dialog => dialog.open")
        page.locator("#figures").screenshot(path=str(OUT / "survey-figures-section.png"))
        report["desktop"] = {"title": page.title(), "papers": 135, "assignments": 444, "broken_images": len(broken_images)}

        mobile = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=1, is_mobile=True)
        mobile_errors = []
        mobile.on("pageerror", lambda error: mobile_errors.append(str(error)))
        mobile.goto(BASE, wait_until="networkidle")
        assert_text(mobile.locator("#metric-studies"), "135")
        width_check = mobile.evaluate("({scroll: document.documentElement.scrollWidth, viewport: window.innerWidth})")
        assert width_check["scroll"] <= width_check["viewport"] + 1, width_check
        mobile.screenshot(path=str(OUT / "survey-mobile-overview.png"), full_page=False)
        mobile.locator("#menu-button").click()
        assert "open" in (mobile.locator("#sidebar").get_attribute("class") or "")
        mobile.locator(".nav-item[href='#papers']").click()
        assert "open" not in (mobile.locator("#sidebar").get_attribute("class") or "")
        mobile.locator("#papers").scroll_into_view_if_needed()
        mobile.wait_for_timeout(200)
        mobile.screenshot(path=str(OUT / "survey-mobile-papers.png"), full_page=False)
        mobile.locator("#global-search").fill("no-such-paper-xyz")
        assert mobile.locator("#empty-state").is_visible()
        mobile.locator("#empty-reset").click()
        assert mobile.locator("#paper-list .paper-row").count() == 12
        report["mobile"] = {"viewport": 390, "document_width": width_check["scroll"], "errors": mobile_errors}
        assert not mobile_errors, mobile_errors

        assert not page_errors, page_errors
        assert not console_errors, console_errors
        assert not failed_requests, failed_requests
        report["console_errors"] = console_errors
        report["page_errors"] = page_errors
        report["failed_requests"] = failed_requests
        browser.close()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    run()
