import logging
import random

import pytest
from faker import Faker

from data.contact_dataset import INVALID_CONTACT_FIELDS
from data.contact_dataset import INVALID_NAME_FIELDS
from data.contact_dataset import INVALID_LAST_NAME_FIELDS
from data.contact_dataset import INVALID_ADDRESS_FIELDS
from models.contact import Contact
from pages.add_contact_page import ContactPage

fake = Faker()
logger = logging.getLogger(__name__)

@pytest.mark.parametrize(
    "phone",
    [
        fake.numerify("05#########"),
        fake.numerify("05#########"),
    ]
)
def test_add_contact_success(authenticated, phone):
    logger.info(f"test_add_contact_success")
    contact_page = ContactPage(authenticated)
    random_suffix = random.randint(10000,1000000)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        # phone=f"05435{random_suffix}",
        phone=phone,
        email=f"test_{random_suffix}@gm.com",
        address=fake.street_address(),
        description=fake.sentence(nb_words=4)

        # "Kristina",
        # "Test",
        # f"05435{random_suffix}",
        # f"test_{random_suffix}@gm.com",
        # "TelAviv",
        # "QA"
    )
    # contact_page.open_contact_form()
    # contact_page.fill_contact_form(contact)
    # contact_page.submit_contact()
    contact_page.create_contact_steps(contact)

    assert contact_page.contact_card_visible(contact.phone)


@pytest.mark.parametrize(
    "phone",
    [
        fake.numerify("05#########"),
    ]
)
def test_add_contact_success_all_req_fields(authenticated, phone):
    contact_page = ContactPage(authenticated)
    random_suffix = random.randint(10000,1000000)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        # phone=f"05435{random_suffix}",
        # phone=fake.numerify("05#########"),
        phone=phone,
        email=fake.email(),
        address=fake.street_address(),
        description = ""

        # "Kristina",
        # "Test",
        # f"05435{random_suffix}",
        # f"test_{random_suffix}@gm.com",
        # "TelAviv",
        # ""
    )

    # contact_page.open_contact_form()
    # contact_page.fill_contact_form(contact)
    # contact_page.submit_contact()
    contact_page.create_contact_steps(contact)

    assert contact_page.contact_card_visible(contact.phone)


# @pytest.mark.parametrize(INVALID_CONTACT_FIELDS)
# def test_add_contact_empty_phone_negative(authenticated, phone):
#     contact_page = ContactPage(authenticated)
#     contact = Contact(
#         fake.first_name(),
#         fake.last_name(),
#         # "",
#         phone,
#         fake.email(),
#         fake.street_address(),
#         fake.sentence(nb_words=2)
#     )
#     contact_page.create_contact_steps(contact)
#     # assert contact_page.is_alert_visible()
#     assert "Phone number must contain only digits" in contact_page.get_alert_text()
#     contact_page.accept_alert()


@pytest.mark.parametrize(
    "field, value, expected_alert",
    INVALID_CONTACT_FIELDS
)
def test_add_contact_invalid_fields_negative(
        authenticated, field, value, expected_alert
):
    logger.info("test_add_contact_invalid_fields_negative")
    contact_page = ContactPage(authenticated)

    random_suffix = random.randint(10000, 1000000)

    contact_data = {
        "name": fake.first_name(),
        "last_name": fake.last_name(),
        "phone": fake.numerify("05#########"),
        "email": f"test_{random_suffix}@gm.com",
        "address": fake.street_address(),
        "description": fake.sentence(nb_words=2)
    }

    contact_data[field] = value

    contact = Contact(**contact_data)

    contact_page.create_contact_steps(contact)

    assert expected_alert in contact_page.get_alert_text()
    contact_page.accept_alert()


@pytest.mark.parametrize(
    "name, expected_card_visible",
    INVALID_NAME_FIELDS
)
def test_add_contact_name_validation(
        authenticated, name, expected_card_visible
):
    logger.info("test_add_contact_name_validation")

    contact_page = ContactPage(authenticated)

    random_suffix = random.randint(10000, 1000000)

    contact_data = {
        "name": name,
        "last_name": fake.last_name(),
        "phone": fake.numerify("05#########"),
        "email": f"test_{random_suffix}@gm.com",
        "address": fake.street_address(),
        "description": fake.sentence(nb_words=2)
    }

    contact = Contact(**contact_data)

    contact_page.create_contact_steps(contact)

    assert contact_page.contact_card_visible(contact.phone) is expected_card_visible


@pytest.mark.parametrize(
    "last_name, expected_card_visible",
    INVALID_LAST_NAME_FIELDS
)
def test_add_contact_last_name_validation(
        authenticated, last_name, expected_card_visible
):
    logger.info("test_add_contact_last_name_validation")

    contact_page = ContactPage(authenticated)

    random_suffix = random.randint(10000, 1000000)

    contact_data = {
        "name": fake.first_name(),
        "last_name": last_name,
        "phone": fake.numerify("05#########"),
        "email": f"test_{random_suffix}@gm.com",
        "address": fake.street_address(),
        "description": fake.sentence(nb_words=2)
    }

    contact = Contact(**contact_data)

    contact_page.create_contact_steps(contact)

    assert contact_page.contact_card_visible(contact.phone) is expected_card_visible


@pytest.mark.parametrize(
    "address, expected_card_visible",
    INVALID_ADDRESS_FIELDS
)
def test_add_contact_address_validation(
        authenticated, address, expected_card_visible
):
    logger.info("test_add_contact_address_validation")

    contact_page = ContactPage(authenticated)

    random_suffix = random.randint(10000, 1000000)

    contact_data = {
        "name": fake.first_name(),
        "last_name": fake.last_name(),
        "phone": fake.numerify("05#########"),
        "email": f"test_{random_suffix}@gm.com",
        "address": address,
        "description": fake.sentence(nb_words=2)
    }

    contact = Contact(**contact_data)

    contact_page.create_contact_steps(contact)

    assert contact_page.contact_card_visible(contact.phone) is expected_card_visible