import logging
import re
from datetime import datetime
from pathlib import Path

import pages.login_page
import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from tests.test_edit_contact import create_contact
from tests.test_login import VALID_EMAIL, VALID_PASSWORD
from utils.logger_config import configure_logger
from utils.selenium_listener import EventSeleniumListener

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=("chrome", "firefox", "edge"),
        help="Browser to run tests against",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode",
    )


def _create_driver(browser: str, headless: bool):
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        return webdriver.Chrome(options=options)

    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)

    if browser == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        return webdriver.Edge(options=options)

    raise pytest.UsageError(f"Unsupported browser: {browser}")


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    logger.info("start browser: %s (headless=%s)", browser, headless)

    raw_driver = _create_driver(browser, headless)
    raw_driver.implicitly_wait(10)
    if not headless:
        raw_driver.maximize_window()
    raw_driver.get("https://telranedu.pages.dev")

    wrapped_driver = EventFiringWebDriver(raw_driver, EventSeleniumListener())
    yield wrapped_driver

    logger.info("end browser")
    wrapped_driver.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "report_" + report.when, report)


@pytest.fixture(autouse=True)
def save_screenshot(request, driver):
    yield
    setup_report = getattr(request.node, "report_setup", None)
    call_report = getattr(request.node, "report_call", None)
    failed = (setup_report and setup_report.failed) or (
        call_report and call_report.failed
    )

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_test_name = re.sub(r'[<>:"/\\|?*]', "_", request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename
    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info("Screenshot saved: %s", screenshot_path)


@pytest.fixture
def authenticated(driver):
    login_page = pages.login_page.LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_on_login_button()

    return driver


@pytest.fixture
def ensure_min_contacts(authenticated):
    contacts_page = ContactsPage(authenticated)
    contact_page = ContactPage(authenticated)

    contacts_page.open_contacts_list()
    while contacts_page.get_contact_cards_number() < 1:
        contact_page.create_contact_steps(create_contact())
        contacts_page.open_contacts_list()
    return authenticated
