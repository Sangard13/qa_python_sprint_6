import pytest
import allure
from pages.main_page import MainPage
from test_data.faq_data import FAQData


class TestImportantQuestions:

    @pytest.mark.faq
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.parametrize("question_index,expected_answer", FAQData.QUESTIONS_AND_ANSWERS)
    def test_each_question_reveals_correct_answer(self, driver, question_index, expected_answer):
        """Тест вопросов о важном"""
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_question_by_index(question_index)

        assert main_page.is_answer_displayed_by_index(question_index)
        actual_text = main_page.get_answer_text_by_index(question_index)
        assert actual_text == expected_answer