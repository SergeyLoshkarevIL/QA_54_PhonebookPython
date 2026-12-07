import pytest

from faker import Faker
fake = Faker()

PHONE_ALERT_TEXT = " Phone not valid: Phone number must contain only digits! And length min 10, max 15!"
EMAIL_ALERT_TEXT = "Email not valid: must be a well-formed email address"
# NAME_FIELDS - не появляется Alert
# LAST_NAME_FIELDS - не появляется Alert
# ADDRESS_FIELDS - не появляется Alert
# DESCRIPTION_FIELDS - не появляется Alert

INVALID_NAME_FIELDS = [
    pytest.param("", False, id="name_is_empty"),                        #Контакт не создаётся
    pytest.param("123456", True, id="name_contains_digits"),            #Контакт создаётся
    pytest.param("@#$%^&*", True, id="name_contains_special_chars"),    #Контакт создаётся
    pytest.param(" " * 20, False, id="name_contains_only_spaces"),      #Контакт не создаётся
    pytest.param("בשכיממ", True, id="name_contains_hebrew_letters")      #Контакт создаётся
]

INVALID_LAST_NAME_FIELDS = [
    pytest.param("", False, id="last_name_is_empty"),                        #Контакт не создаётся
    pytest.param("123456", True, id="last_name_contains_digits"),            #Контакт создаётся
    pytest.param("@#$%^&*", True, id="last_name_contains_special_chars"),    #Контакт создаётся
    pytest.param("דדדעער", True, id="last_name_contains_hebrew_letters"),    #Контакт создаётся
]

INVALID_PHONE_FIELDS = [
    pytest.param("phone", "1234", PHONE_ALERT_TEXT, id="phone_is_too_short"),
    pytest.param("phone", fake.numerify("#" * 20), PHONE_ALERT_TEXT, id="phone_is_too_long"),
    pytest.param("phone", "djfhbdkjfgkldfkl", PHONE_ALERT_TEXT, id="phone_contains_letters"),
    pytest.param("phone", "054-123-4567", PHONE_ALERT_TEXT, id="phone_contains_special_chars"),
]
INVALID_EMAIL_FIELDS = [
    pytest.param("email", "djfhbdkjfgkldfkl", EMAIL_ALERT_TEXT, id="email_without_@_dot"),
    pytest.param("email", "testgmail.com", EMAIL_ALERT_TEXT, id="email_without_@"),
    pytest.param("email", "test@", EMAIL_ALERT_TEXT, id="email_without_domain"),
    pytest.param("email", "@gmail.com", EMAIL_ALERT_TEXT, id="email_without_name"),
    # pytest.param("email", "test@gmail.דעעדע", EMAIL_ALERT_TEXT, id="email_with_hebrew"),    #Контакт создаётся
]

INVALID_ADDRESS_FIELDS = [
    pytest.param("", False, id="address_is_empty"),                        #Контакт не создаётся
    pytest.param("123456", True, id="address_contains_digits"),            #Контакт создаётся
    pytest.param("@#$%^&*", True, id="address_contains_special_chars"),    #Контакт создаётся
    pytest.param("דדדעער", True, id="address_contains_hebrew_letters"),      #Контакт создаётся
]



INVALID_CONTACT_FIELDS = INVALID_PHONE_FIELDS + INVALID_EMAIL_FIELDS