import pytest
from faker import Faker

fake = Faker()

PHONE_ALERT_TEXT = " Phone not valid: Phone number must contain only digits! And length min 10, max 15!"
EMAIL_ALERT_TEXT = "Email not valid: должно иметь формат адреса электронной почты"

INVALID_CONTACT_FIELDS = [
    pytest.param("phone", "1234", PHONE_ALERT_TEXT, id = "phone_is_empty"),
    pytest.param("phone", fake.numerify("#" *20), PHONE_ALERT_TEXT, id = "phone_is_invalid"),
    pytest.param("phone", "sdfsdfsdfsdfsdfsdf", PHONE_ALERT_TEXT, id = "phone_is_invalid"),
    pytest.param("email", "fdghrthrdhfhfdhg", EMAIL_ALERT_TEXT, id = "email_is_invalid"),
]