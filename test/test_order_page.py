import pytest
import allure

from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from page_objects.home_page_objects import HomePageSamokat
from page_objects.order_page_objects import OrderPageSamokat
from locators.home_page_locators import Locators as HomeLocators
from locators.order_page_locators import Locators

class TestOrderPage:
    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.driver.get('https://qa-scooter.education-services.ru/')

        cls.home_page = HomePageSamokat(cls.driver)
        cls.home_page.wait_for_load_home_page()
        cls.order_page = OrderPageSamokat(cls.driver)

    @allure.title('Оформление заказа на самокат')
    @allure.description('Проверка всего флоу позитивного сценария с двумя наборами данных. Проверка через две точки входа в сценарий: кнопка «Заказать» вверху страницы и внизу.')
    @pytest.mark.parametrize(
        'order_button, name, surname, address, phone, comment',
        [
            [HomeLocators.TOP_ORDER_BUTTON, 'Алена', 'Апина', 'Москва', '+79011111111', 'Комментарий'],
            [HomeLocators.DOWN_ORDER_BUTTON, 'Михаил', 'Иванов', 'Санкт-Петербург', '+79999999999', '']
        ]
    )

    def test_create_order(self, order_button, name, surname, address, phone, comment):
        self.driver.get('https://qa-scooter.education-services.ru/')
        self.home_page.wait_for_load_home_page()
        
        self.home_page.click_order_button_to_start(order_button)
        self.order_page.create_order(name, surname, address, phone, comment)
        assert WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(Locators.SUCCESS_ORDER_MESSAGE))
        self.driver.find_element(*Locators.ORDER_STATUS_BUTTON).click()


    @allure.title('Проверка перехода на главную страницу "Самоката" по логотипу "Самокат"')
    @allure.description('Проверка URL главной страницы после нажатия на логотип Самоката')   
    def test_check_samokat_logo_url(self):
        self.order_page.click_samokat_logo()
        current_url = self.driver.current_url
        assert current_url == 'https://qa-scooter.education-services.ru/'


    @allure.title('Проверка перехода на Дзен по логотипу Яндекса')
    @allure.description('Проверка открытия сайта Дзен в новой вкладке после нажатия на логотип Яндекса')
    def test_check_yandex_logo_url(self):
        old_window = self.driver.window_handles
        self.order_page.click_yandex_logo()
        WebDriverWait(self.driver, 10).until(expected_conditions.number_of_windows_to_be(2))
        new_window = [window for window in self.driver.window_handles if window not in old_window][0]
        self.driver.switch_to.window(new_window)
        assert 'dzen.ru' in self.driver.current_url

    @classmethod
    def teardown_class(cls):
        cls.driver.quit() 
