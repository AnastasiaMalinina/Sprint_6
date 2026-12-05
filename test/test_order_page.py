import pytest
import allure

from page_objects.home_page_objects import HomePageSamokat
from page_objects.order_page_objects import OrderPageSamokat
from data.order_data import ORDER_DATA
from data.urls import HOME_PAGE_URL

class TestOrderPage():
    
    @allure.title('Оформление заказа на самокат')
    @allure.description('Проверка всего флоу позитивного сценария с двумя наборами данных. Проверка через две точки входа в сценарий: кнопка «Заказать» вверху страницы и внизу.')
    @pytest.mark.parametrize('order_data', ORDER_DATA)

    def test_create_order(self, driver, order_data):
        home_page = HomePageSamokat(driver)
        order_page = OrderPageSamokat(driver)

        home_page.open_url(HOME_PAGE_URL)
        home_page.wait_for_load_home_page()

        home_page.click_order_button_to_start(order_data['entry_point'])
        order_page.create_order(order_data['order_data'])

        assert order_page.is_success_order_message_visible()
        order_page.click_order_status_button()

