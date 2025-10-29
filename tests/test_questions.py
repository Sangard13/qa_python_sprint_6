import pytest
import allure
from data import TestData


class TestQuestions:

    @allure.title("Проверка ответа на вопрос {question_num}")
    @pytest.mark.parametrize("question_num", [1, 2, 3, 4, 5, 6, 7, 8])
    def test_question_dropdown_opens_correct_text(self, driver, question_num):
        """
        Проверка выпадающего списка 'Вопросы о важном'
        При нажатии на каждый вопрос открывается соответствующий текст
        """
        # Импортируем здесь, чтобы избежать циклических зависимостей
        from pages.main_page import MainPage

        main_page = MainPage(driver)

        # Получаем ожидаемый текст из TestData
        expected_answer = TestData.EXPECTED_ANSWERS[question_num]

        with allure.step(f"Прокрутить до раздела с вопросами"):
            main_page.scroll_to_questions()

        with allure.step(f"Нажать на вопрос номер {question_num}"):
            main_page.click_question(question_num)

        with allure.step("Проверить, что ответ отображается с правильным текстом"):
            assert main_page.is_answer_visible(question_num), f"Ответ на вопрос {question_num} не отображается"

            actual_text = main_page.get_answer_text(question_num)
            assert actual_text == expected_answer, (
                f"Для вопроса {question_num}:\n"
                f"Ожидался текст: '{expected_answer}'\n"
                f"Но получен: '{actual_text}'"
            )