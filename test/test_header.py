import allure

from data.urls import HOME_PAGE_URL
from page_objects.header_objects import HeaderSamokat

class TestHeader():

    @allure.title('Проверка перехода на главную страницу по логотипу Самоката')
    @allure.description('Проверка перехода на главную страницу при нажатии на логотип Самоката')
    def test_check_samokat_logo_url(self, driver):
        header = HeaderSamokat(driver)
        header.click_samokat_logo()
        assert header.get_current_url() == HOME_PAGE_URL

    @allure.title('Проверка перехода на Дзен по логотипу Яндекса')
    @allure.description('Проверка открытия сайта Дзен в новой вкладке после нажатия на логотип Яндекса')
    def test_check_yandex_logo_url(self, driver):
        header = HeaderSamokat(driver)
        assert header.click_yandex_logo()
