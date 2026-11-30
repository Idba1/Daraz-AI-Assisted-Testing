"""Create a browser page with external requests disabled."""

from playwright.sync_api import Page, Route, sync_playwright


def offline_page(context) -> Page:
    driver = sync_playwright().start()
    context.add_cleanup(driver.stop)
    browser = driver.chromium.launch(
        channel="chrome",
        headless=not context.config.userdata.getbool("headed", False),
        timeout=10000,
    )
    context.add_cleanup(browser.close)
    browser_context = browser.new_context(offline=True, service_workers="block")
    context.add_cleanup(browser_context.close)
    browser_context.route("**/*", _abort_network)
    return browser_context.new_page()


def _abort_network(route: Route):
    route.abort()
