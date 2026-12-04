import allure

from data.urls import HOME_PAGE_URL
from page_objects.base_page_objects import BasePageSamokat


class TestBasePage():

    @allure.title('Проверка перехода на главную страницу по логотипу Самоката')
    @allure.description('Проверка перехода на главную страницу при нажатии на логотип Самоката')
    def test_check_samokat_logo_url(self, driver):
        base_page = BasePageSamokat(driver)
        base_page.click_samokat_logo()
        assert base_page.get_current_url() == HOME_PAGE_URL

    @allure.title('Проверка перехода на Дзен по логотипу Яндекса')
    @allure.description('Проверка открытия сайта Дзен в новой вкладке после нажатия на логотип Яндекса')
    def test_check_yandex_logo_url(self, driver):
        base_page = BasePageSamokat(driver)
        assert base_page.click_yandex_logo()
