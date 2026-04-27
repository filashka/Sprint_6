import allure
import pytest

from pages.main_page import MainPage
from data import FAQ_DATA


@allure.feature("FAQ")
class TestFAQ:
    @allure.title("Проверка ответа на вопрос FAQ #{index}")
    @pytest.mark.parametrize("index, expected_answer", FAQ_DATA)
    def test_faq_answer(self, driver, index, expected_answer):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.scroll_to_faq()
        main_page.click_faq_question(index)
        actual_answer = main_page.get_faq_answer_text(index)

        assert actual_answer == expected_answer
