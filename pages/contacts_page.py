import logging
import time

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class ContactsPage(BasePage):
    CONTACTS_LINK = (By.CSS_SELECTOR, "[href='/contacts']")
    CONTACTS_CARDS = (By.CLASS_NAME, "contact-item_card__2SOIM")

    BUTTON_EDIT = (By.XPATH, "//button[text()='Edit']")
    EDIT_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    EDIT_LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    EDIT_PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Phone']")
    EDIT_EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='email']")
    EDIT_ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    EDIT_DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='desc']")
    EDIT_SAVE_BUTTON = (By.XPATH, "//button[text()='Save']")
    DETAILS_CARD = (By.CLASS_NAME, 'contact-item-detailed_card__50dTS')
    BUTTON_REMOVE = (By.XPATH, "//button[.='Remove']")

    def open_contacts_list(self):
        WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(self.CONTACTS_LINK))
        self.click(self.CONTACTS_LINK)
        WebDriverWait(self.driver, 5).until(EC.url_contains("/contacts"))
        # time.sleep(1)

    # def get_contact_cards(self, phone):
    #     return self.driver.find_elements(By.XPATH, f"//h3[text()='{phone}']")
    def get_contact_cards_number(self):
        return len(self.driver.find_elements(*self.CONTACTS_CARDS))

    def contact_cards_visible(self, phone):
        locator = self.get_card_locator(phone)
        element = WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))
        return element.is_displayed()

    def is_contact_form_visible(self):
        return self.find(self.EDIT_NAME_INPUT).is_displayed()

    def open_contact_details_card(self, phone):
        # card = self.driver.find_element(By.XPATH, f"//h3[contains(text(),'{phone}')]/..").click()
        logger.info(f"Opening contact details card: {phone}")
        self.click(self.get_card_locator(phone))

    @staticmethod   # позволяет найти локатор по нужному нам телефону
    def get_card_locator(phone):
        return By.XPATH, f"//h3[contains(text(), '{phone}')]"

    def open_edit_mode(self):
        logger.info(f"Opening edit mode")
        self.click(self.BUTTON_EDIT)

    def set_edit_mode(self,locator,value):
        self.fill(locator,value)

    def submit_edit(self):
        logger.info(f"Submitting edit mode")
        self.click(self.EDIT_SAVE_BUTTON)
        # time.sleep(1)
        WebDriverWait(self.driver, 5).until(
            EC.invisibility_of_element_located(self.EDIT_NAME_INPUT))

    def contact_name_for_phone(self, phone):
        card = self.find((By.CSS_SELECTOR, ".contact-item-detailed_card__50dTS h2"))
        return card.text.split()[0]

    def contact_last_name(self):
        card = self.find((By.CSS_SELECTOR, ".contact-item-detailed_card__50dTS h2"))
        return card.text.split()[1]

    def contact_email(self):
        card = self.find(self.DETAILS_CARD)
        return card.text.split()[3]

    def remove_current_contact(self):
        logger.info(f"Removing current contact")
        self.click(self.BUTTON_REMOVE)
        # time.sleep(1)
        WebDriverWait(self.driver, 5).until(
            EC.invisibility_of_element_located(self.DETAILS_CARD))

    def open_first_contact(self):
        # cards = self.driver.find_elements(*self.CONTACTS_CARDS)
        # first_card = cards[0]
        # ИЗМЕНЕНО: вместо немедленного поиска ждём кликабельности
        first_card = WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(self.CONTACTS_CARDS))

        first_card.click()

    # def remove_all_contacts(self):
    #     logger.info(f"Removing all contacts")
    #     while self.get_contact_cards_number()>0:
    #         self.open_first_contact()
    #         self.remove_current_contact()


    def remove_all_contacts(self):
        logger.info("Removing all contacts")

        while self.get_contact_cards_number() > 0:
            # ДОБАВЛЕНО: запоминаем количество контактов до удаления
            count_before = self.get_contact_cards_number()

            self.open_first_contact()
            self.remove_current_contact()

            # ДОБАВЛЕНО: ждём, пока количество карточек уменьшится на одну
            WebDriverWait(self.driver, 5).until(
                lambda driver: len(
                    driver.find_elements(*self.CONTACTS_CARDS)
                ) == count_before - 1
            )