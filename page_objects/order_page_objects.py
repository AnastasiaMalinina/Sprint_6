import allure

from page_objects.base_page_objects import BasePageSamokat
from data.urls import HOME_PAGE_URL, ORDER_PAGE_URL

from locators.order_page_locators import OrderLocators

class OrderPageSamokat(BasePageSamokat):
    
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Открытие страницы оформления заказа')
    def open_order_page(self):
        self.open_url(ORDER_PAGE_URL)

    @allure.step('Ввод имени')
    def set_name_order(self, name):
        self.send_keys_to_element(OrderLocators.NAME_ORDER_INPUT, name)

    @allure.step('Ввод фамилии')
    def set_surname_order(self, surname):
        self.send_keys_to_element(OrderLocators.SURNAME_ORDER_INPUT, surname)

    @allure.step('Ввод адреса')
    def set_address_order(self, address):
        self.send_keys_to_element(OrderLocators.ADDRESS_ORDER_INPUT, address)

    @allure.step('Выбор станции метро')
    def set_station_order(self):
        self.click_when_clickable(OrderLocators.METRO_ORDER_PLACEHOLDER)
        self.click_when_clickable(OrderLocators.STATION_ORDER_DROPDOWN)

    @allure.step('Ввод номера телефона')
    def set_telephone_number(self, phone):
        self.send_keys_to_element(OrderLocators.PHONE_ORDER_INPUT, phone)

    @allure.step('Нажатие кнопки «Далее»')
    def click_next_button(self):
        self.click_when_clickable(OrderLocators.NEXT_ORDER_BUTTON)

    @allure.step('Выбор даты доставки')
    def set_date_order(self):
        self.click_element(OrderLocators.DATE_ORDER_TITLE)
        self.click_element(OrderLocators.DATE_ORDER_DATEPICKER)

    @allure.step('Выбор срока аренды')
    def set_rent_period(self):
        self.click_element(OrderLocators.RENT_PERIOD_ORDER_TITLE)
        self.click_element(OrderLocators.RENT_PERIOD_DROPDOWN)

    @allure.step('Выбор цвета самоката')
    def set_colour(self):
        self.click_element(OrderLocators.COLOUR_ORDER_CHECKBOX)

    @allure.step('Ввод комментария курьеру')
    def set_comment(self, comment):
        self.send_keys_to_element(OrderLocators.COMMENT_ORDER_INPUT, comment)

    @allure.step('Нажатие кнопки «Заказать»')
    def click_order_button_to_finish(self):
        self.click_when_clickable(OrderLocators.ORDER_BUTTON)

    @allure.step('Подтверждение заказа')
    def click_to_confirm_order(self):
        self.click_when_clickable(OrderLocators.YES_ORDER_BUTTON)

    @allure.step('Оформление заказа')
    def create_order(self, order_data):
        self.set_name_order(order_data['name'])
        self.set_surname_order(order_data['surname'])
        self.set_address_order(order_data['address'])
        self.set_station_order()
        self.set_telephone_number(order_data['phone'])
        self.click_next_button()
        self.set_date_order()
        self.set_rent_period()
        self.set_colour()
        self.set_comment(order_data['comment'])
        self.click_order_button_to_finish()
        self.click_to_confirm_order()

    @allure.step('Проверка отображения сообщения об успешном заказе')
    def is_success_order_message_visible(self):
        return self.wait_for_element_visible(OrderLocators.SUCCESS_ORDER_MESSAGE)

    @allure.step('Нажатие кнопки «Посмотреть статус»')
    def click_order_status_button(self):
        self.click_when_clickable(OrderLocators.ORDER_STATUS_BUTTON)

    