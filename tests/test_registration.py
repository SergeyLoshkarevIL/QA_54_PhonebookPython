import logging
import uuid

from pages.registration_page import RegistrationPage
logger = logging.getLogger(__name__)


VALID_EMAIL = f"manuel_{uuid.uuid4().hex[:8]}@gmail.com"
VALID_PASSWORD = "Manuel12349$"
INVALID_EMAIL = "manuelgmail.com"
INVALID_PASSWORD = "Manuel12345"
INVALID_PASSWORD_EMAIL = f"manuel_{uuid.uuid4().hex[:8]}@gmail.com"


def test_valid_login_success(driver):
    logger.info("Starting test_valid_login_success")

    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    registration_page.fill_email_field(VALID_EMAIL)
    registration_page.fill_password_field(VALID_PASSWORD)
    registration_page.click_on_registration_button()

    assert registration_page.is_sign_out_displayed()
    logger.info("Registration with valid credentials successful")

def test_registration_with_invalid_email(driver):
    logger.info("Starting test_registration_with_invalid_email")

    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    registration_page.fill_email_field(INVALID_EMAIL)
    registration_page.fill_password_field(VALID_PASSWORD)
    registration_page.click_on_registration_button()

    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()
    logger.info("Registration rejected: invalid email")

def test_registration_with_invalid_password(driver):
    logger.info("Starting test_registration_with_invalid_password")

    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    registration_page.fill_email_field(VALID_EMAIL)
    registration_page.fill_password_field(INVALID_PASSWORD)
    registration_page.click_on_registration_button()

    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()
    logger.info("Registration rejected: invalid password")

def test_registration_existed_user(driver):
    logger.info("Starting test_registration_existed_user")

    registration_page = RegistrationPage(driver)
    registration_page.open_registration_page()
    registration_page.fill_email_field("manuel@gmail.com")
    registration_page.fill_password_field("Manuel12345$")
    registration_page.click_on_registration_button()

    assert registration_page.get_alert_text() == "User already exist"
    registration_page.accept_alert()
    logger.info("Registration rejected: user already exists")