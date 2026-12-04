import pytest
import allure

from page_objects.home_page_objects import HomePageSamokat
from data import answers

class TestHomePage():
    
    @allure.title('Проверка ответов в разделе «Вопросы о важном»')
    @allure.description('Проверка соответствия ответов ожидаемому тексту при раскрытии каждого вопроса')
    @pytest.mark.parametrize('arrow_id, arrow_answer_id, expected_arrow_answer', answers.FAQ_ANSWERS)

    def test_get_arrow_answer(self, driver, arrow_id, arrow_answer_id, expected_arrow_answer):
        home_page = HomePageSamokat(driver)
        home_page.scroll_home_page()
        home_page.click_the_arrow(arrow_id)
        actual_arrow_answer = home_page.get_arrow_answer(arrow_answer_id)
        assert actual_arrow_answer == expected_arrow_answer


