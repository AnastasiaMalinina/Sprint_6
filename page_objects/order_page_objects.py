from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.order_page_locators import Locators

class OrderPageSamokat:
    def __init__(self, driver):
        self.driver = driver

    def set_name_order(self, name):
        self.driver.find_element(*Locators.NAME_ORDER_INPUT).send_keys(name)

    def set_surname_order(self, surname):
        self.driver.find_element(*Locators.SURNAME_ORDER_INPUT).send_keys(surname)

    def set_address_order(self, address):
        self.driver.find_element(*Locators.ADDRESS_ORDER_INPUT).send_keys(address)

    def set_station_order(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(Locators.METRO_ORDER_PLACEHOLDER)).click()
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(Locators.STATION_ORDER_DROPDOWN)).click()
        
    def set_telephone_number(self, phone):
        self.driver.find_element(*Locators.PHONE_ORDER_INPUT).send_keys(phone)

    def click_next_button(self):
        self.driver.find_element(*Locators.NEXT_ORDER_BUTTON).click()

    def set_date_order(self):
        self.driver.find_element(*Locators.DATE_ORDER_TITLE).click()
        self.driver.find_element(*Locators.DATE_ORDER_DATEPICKER).click()

    def set_rent_period(self):
        self.driver.find_element(*Locators.RENT_PERIOD_ORDER_TITLE).click()
        self.driver.find_element(*Locators.RENT_PERIOD_DROPDOWN).click()

    def set_colour(self):
        self.driver.find_element(*Locators.COLOUR_ORDER_CHECKBOX).click()

    def set_comment(self, comment):
        self.driver.find_element(*Locators.COMMENT_ORDER_INPUT).send_keys(comment)

    def click_order_button_to_finish(self):
        button = WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(Locators.ORDER_BUTTON))
        button.click()

    def click_to_confirm_order(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(Locators.YES_ORDER_BUTTON)).click()

    def create_order(self, name, surname, address, phone, comment):
        self.set_name_order(name)
        self.set_surname_order(surname)
        self.set_address_order(address)
        self.set_station_order()
        self.set_telephone_number(phone)
        self.click_next_button()
        self.set_date_order()
        self.set_rent_period()
        self.set_colour()
        self.set_comment(comment)
        self.click_order_button_to_finish()
        self.click_to_confirm_order()

    def click_samokat_logo(self):
        self.driver.find_element(*Locators.LOGO_SAMOKAT).click()

    def click_yandex_logo(self):
        self.driver.find_element(*Locators.LOGO_YANDEX).click()