import allure

from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.base_page_locators import BaseLocators
from data.urls import HOME_PAGE_URL, ORDER_PAGE_URL

class BasePageSamokat:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Поиск элемента')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Поиск элементов')
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step('Нажатие на элемент')
    def click_element(self, locator):
        self.find_element(locator).click()

    @allure.step('Ввод текста в элемент')
    def send_keys_to_element(self, locator, text):
        self.find_element(locator).send_keys(text)

    @allure.step('Получение текста элемента')
    def get_element_text(self, locator):
        return self.find_element(locator).text

    @allure.step('Ожидание видимости элемента')
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    @allure.step('Ожидание кликабельности элемента')
    def wait_for_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    @allure.step('Нажатие после ожидания кликабельности')
    def click_when_clickable(self, locator, timeout=10):
        self.wait_for_element_clickable(locator, timeout).click()

    @allure.step('Прокрутка страницы вниз')
    def scroll_to_bottom(self):
        self.driver.execute_script(
            'window.scrollTo(0, document.body.scrollHeight);'
        )

    @allure.step('Прокрутка страницы до указанной позиции')
    def scroll_to_position(self, position):
        self.driver.execute_script(
            f'window.scrollTo(0, document.body.scrollHeight * {position});'
        )

    @allure.step('Переход по URL')
    def open_url(self, url):
        self.driver.get(url)

    @allure.step('Получение текущего URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Ожидание перехода по URL')
    def wait_for_url(self, url, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.url_to_be(url)
        )

    @allure.step('Ожидание URL, содержащего указанный текст')
    def wait_for_url_contains(self, text, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.url_contains(text)
        )

    @allure.step('Получение открытых окон браузера')
    def get_window_handles(self):
        return self.driver.window_handles

    @allure.step('Ожидание открытия нужного количества окон')
    def wait_for_number_of_windows(self, number, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.number_of_windows_to_be(number)
        )

    @allure.step('Переключение на окно браузера')
    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)

    @allure.step('Получение нового окна браузера')
    def get_new_window_handle(self, old_handles):
        new_handles = [
            handle
            for handle in self.get_window_handles()
            if handle not in old_handles
        ]
        return new_handles[0]

    @allure.step('Нажатие на верхнюю кнопку «Заказать»')
    def click_top_order_button(self):
        self.driver.find_element(*BaseLocators.TOP_ORDER_BUTTON).click()

    @allure.step('Переход на главную страницу по логотипу Самоката')
    def click_samokat_logo(self):
        self.click_element(BaseLocators.LOGO_SAMOKAT)
        return self.wait_for_url(HOME_PAGE_URL)
    
    @allure.step('Переход на Дзен по логотипу Яндекса')
    def click_yandex_logo(self):
        old_windows = self.get_window_handles()
    
        self.click_element(BaseLocators.LOGO_YANDEX)
        self.wait_for_number_of_windows(2, 10)
    
        new_window = self.get_new_window_handle(old_windows)
        self.switch_to_window(new_window)
    
        return self.wait_for_url_contains('dzen.ru', 15)