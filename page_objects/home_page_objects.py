from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By

from locators.home_page_locators import Locators

class HomePageSamokat:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_load_home_page(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(Locators.IMPORTANT_QUESTIONS_HEADER))

    def scroll_home_page(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def click_the_arrow(self, arrow_id):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable((By.ID, arrow_id))).click()

    def get_arrow_answer(self, arrow_answer_id):
        return self.driver.find_element(By.ID, arrow_answer_id).text

    def click_order_button_to_start(self, order_button):
        if order_button == Locators.DOWN_ORDER_BUTTON:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight * 0.6);")

        button = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(order_button)
        )
        button.click()