import pytest
import allure


class TestFAQSection:
    # Ожидаемые ответы на вопросы
    EXPECTED_ANSWERS = {
        1: "Сутки — 400 рублей. Оплата курьеру — наличными или картой.",
        2: "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.",
        3: "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.",
        4: "Только начиная с завтрашнего дня. Но скоро станем расторопнее.",
        5: "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.",
        6: "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
        7: "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
        8: "Да, обязательно. Всем самокатов! И Москве, и Московской области."
    }

    @allure.title("Проверка раскрывающихся вопросов")
    @allure.description("Тестирование что при клике на вопрос отображается правильный ответ")
    @pytest.mark.parametrize("question_number", [1, 2, 3, 4, 5, 6, 7, 8])
    def test_question_reveals_correct_answer(self, driver, question_number):
        """Проверка что каждый вопрос раскрывает соответствующий текст ответа"""
        from pages.main_page import MainPage

        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open()

        with allure.step("Прокрутить до раздела с вопросами"):
            main_page.scroll_to_questions()

        with allure.step(f"Нажать на вопрос номер {question_number}"):
            main_page.click_question(question_number)

        with allure.step("Проверить что ответ отображается"):
            is_visible = main_page.is_answer_visible(question_number)
            assert is_visible, f"Ответ на вопрос {question_number} не отображается"

        with allure.step("Проверить текст ответа"):
            actual_answer = main_page.get_answer_text(question_number)
            expected_answer = self.EXPECTED_ANSWERS[question_number]
            assert actual_answer == expected_answer, (
                f"Для вопроса {question_number} ожидался текст: '{expected_answer}', "
                f"но получен: '{actual_answer}'"
            )

    @allure.title("Проверка последовательного раскрытия вопросов")
    def test_sequential_questions_expansion(self, driver):
        """Проверка что можно последовательно раскрывать разные вопросы"""
        from pages.main_page import MainPage

        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open()

        with allure.step("Прокрутить до раздела с вопросами"):
            main_page.scroll_to_questions()

        # Проверяем несколько вопросов последовательно
        test_questions = [1, 3, 5, 7]

        for question_num in test_questions:
            with allure.step(f"Работа с вопросом {question_num}"):
                with allure.step(f"Нажать на вопрос {question_num}"):
                    main_page.click_question(question_num)

                with allure.step(f"Проверить отображение ответа {question_num}"):
                    assert main_page.is_answer_visible(question_num), \
                        f"Ответ на вопрос {question_num} не отображается"

                with allure.step(f"Проверить текст ответа {question_num}"):
                    actual_text = main_page.get_answer_text(question_num)
                    expected_text = self.EXPECTED_ANSWERS[question_num]
                    assert actual_text == expected_text, \
                        f"Неверный текст ответа для вопроса {question_num}"