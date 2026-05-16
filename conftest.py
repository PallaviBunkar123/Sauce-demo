import base64

import pytest
from pytest_html import extras

from utils.config import REPORTS_DIR, SCREENSHOTS_DIR
from utils.driver_factory import create_driver
from utils.screenshot import take_screenshot


@pytest.fixture
def driver():
    browser = create_driver()
    yield browser
    browser.quit()


def pytest_configure(config):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.hookimpl(optionalhook=True)
def pytest_html_report_title(report):
    return "Sauce Demo Assessment Report"


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    drv = item.funcargs.get("driver")
    if not drv:
        return

    status = report.outcome
    path = take_screenshot(drv, item.name, status)

    report_extras = getattr(report, "extras", [])
    with open(path, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()
    report_extras.append(extras.image(encoded, mime_type="image/png", extension="png"))
    report_extras.append(extras.html(f"<p>Saved: <code>{path}</code></p>"))
    report.extras = report_extras
