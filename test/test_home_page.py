import pytest
import allure

from selenium import webdriver
from page_objects.home_page_objects import HomePageSamokat

class TestHomePage:
    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.driver.get('https://qa-scooter.education-services.ru/')

        cls.home_page = HomePageSamokat(cls.driver)
        cls.home_page.wait_for_load_home_page()


    @allure.title('Проверка ответов в разделе «Вопросы о важном»')
    @allure.description('Проверка соответствия ответов ожидаемому тексту при раскрытии каждого вопроса')
    @pytest.mark.parametrize(
        'arrow_id, arrow_answer_id, expected_arrow_answer',
        [
            ['accordion__heading-0', 'accordion__panel-0',
             'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'],

            ['accordion__heading-1', 'accordion__panel-1',
             'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'],

            ['accordion__heading-2', 'accordion__panel-2',
             'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'],

            ['accordion__heading-3', 'accordion__panel-3',
             'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'],

            ['accordion__heading-4', 'accordion__panel-4',
             'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'],

            ['accordion__heading-5', 'accordion__panel-5',
             'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'],

            ['accordion__heading-6', 'accordion__panel-6',
             'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'],

            ['accordion__heading-7', 'accordion__panel-7',
             'Да, обязательно. Всем самокатов! И Москве, и Московской области.']
        ]
    )

    def test_get_arrow_answer(self, arrow_id, arrow_answer_id, expected_arrow_answer):
        self.home_page.scroll_home_page()
        self.home_page.click_the_arrow(arrow_id)
        actual_arrow_answer = self.home_page.get_arrow_answer(arrow_answer_id)
        assert actual_arrow_answer == expected_arrow_answer

    @classmethod
    def teardown_class(cls):
        cls.driver.quit() 
