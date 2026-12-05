import allure

from locators.header_locators import HeaderLocators
from page_objects.base_page_objects import BasePageSamokat
from data.urls import HOME_PAGE_URL, ORDER_PAGE_URL

class HeaderSamokat(BasePageSamokat):   

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Нажатие на верхнюю кнопку «Заказать»')
    def click_top_order_button(self):
        self.driver.find_element(*HeaderLocators.TOP_ORDER_BUTTON).click()

    @allure.step('Переход на главную страницу по логотипу Самоката')
    def click_samokat_logo(self):
        self.click_element(HeaderLocators.LOGO_SAMOKAT)
        return self.wait_for_url(HOME_PAGE_URL)
    
    @allure.step('Переход на Дзен по логотипу Яндекса')
    def click_yandex_logo(self):
        old_windows = self.get_window_handles()
    
        self.click_element(HeaderLocators.LOGO_YANDEX)
        self.wait_for_number_of_windows(2, 10)
    
        new_window = self.get_new_window_handle(old_windows)
        self.switch_to_window(new_window)
    
        return self.wait_for_url_contains('dzen.ru', 15)