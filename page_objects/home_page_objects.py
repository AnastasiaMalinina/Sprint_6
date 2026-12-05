import allure

from selenium.webdriver.common.by import By

from locators.home_page_locators import HomeLocators
from locators.header_locators import HeaderLocators
from page_objects.base_page_objects import BasePageSamokat

class HomePageSamokat(BasePageSamokat):
    
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Ожидание загрузки главной страницы')
    def wait_for_load_home_page(self):
        self.wait_for_element_visible(HomeLocators.IMPORTANT_QUESTIONS_HEADER)

    @allure.step('Прокрутка главной страницы вниз')
    def scroll_home_page(self):
        self.scroll_to_bottom()

    @allure.step('Нажатие на стрелку вопроса')
    def click_the_arrow(self, arrow_id):
        self.click_when_clickable((By.ID, arrow_id))

    @allure.step('Получение ответа на вопрос')
    def get_arrow_answer(self, arrow_answer_id):
        return self.get_element_text((By.ID, arrow_answer_id))

    @allure.step('Нажатие на кнопку заказа на главной странице')
    def click_order_button_to_start(self, entry_point):
        if entry_point == 'top':
            order_button = HeaderLocators.TOP_ORDER_BUTTON
        elif entry_point == 'down':
            self.scroll_to_position(0.6)
            order_button = HomeLocators.DOWN_ORDER_BUTTON

        self.click_when_clickable(order_button)