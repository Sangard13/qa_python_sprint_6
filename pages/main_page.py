from .base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self._accept_cookies()

    def _accept_cookies(self):
        """Принятие кук на главной странице"""
        try:
            cookie_button = self.find_element(MainPageLocators.COOKIE_BUTTON, timeout=3)
            cookie_button.click()
            print("✓ Куки приняты")
        except:
            pass  # Если кнопки нет или не кликается, просто продолжаем

    def open(self):
        """Открыть главную страницу"""
        self.driver.get("https://qa-scooter.praktikum-services.ru/")
        self._accept_cookies()

    def click_order_button_header(self):
        """Нажать верхнюю кнопку 'Заказать'"""
        self.click_element(MainPageLocators.ORDER_BUTTON_HEADER)

    def click_order_button_footer(self):
        """Нажать нижнюю кнопку 'Заказать'"""
        # Прокручиваем к кнопке для уверенности
        element = self.find_element(MainPageLocators.ORDER_BUTTON_FOOTER)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.click_element(MainPageLocators.ORDER_BUTTON_FOOTER)

    def click_scooter_logo(self):
        """Нажать на логотип Самоката"""
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        """Нажать на логотип Яндекса"""
        self.click_element(MainPageLocators.YANDEX_LOGO)

    def scroll_to_questions(self):
        """Прокрутить до раздела с вопросами"""
        questions_section = self.find_element(MainPageLocators.QUESTIONS_SECTION)
        self.driver.execute_script("arguments[0].scrollIntoView();", questions_section)

    def click_question(self, question_number):
        """Нажать на вопрос по номеру"""
        questions = {
            1: MainPageLocators.QUESTION_1,
            2: MainPageLocators.QUESTION_2,
            3: MainPageLocators.QUESTION_3,
            4: MainPageLocators.QUESTION_4,
            5: MainPageLocators.QUESTION_5,
            6: MainPageLocators.QUESTION_6,
            7: MainPageLocators.QUESTION_7,
            8: MainPageLocators.QUESTION_8
        }
        self.click_element(questions[question_number])

    def get_answer_text(self, answer_number):
        """Получить текст ответа по номеру"""
        answers = {
            1: MainPageLocators.ANSWER_1,
            2: MainPageLocators.ANSWER_2,
            3: MainPageLocators.ANSWER_3,
            4: MainPageLocators.ANSWER_4,
            5: MainPageLocators.ANSWER_5,
            6: MainPageLocators.ANSWER_6,
            7: MainPageLocators.ANSWER_7,
            8: MainPageLocators.ANSWER_8
        }
        return self.get_text(answers[answer_number])

    def is_answer_visible(self, answer_number):
        """Проверить, видим ли ответ"""
        answers = {
            1: MainPageLocators.ANSWER_1,
            2: MainPageLocators.ANSWER_2,
            3: MainPageLocators.ANSWER_3,
            4: MainPageLocators.ANSWER_4,
            5: MainPageLocators.ANSWER_5,
            6: MainPageLocators.ANSWER_6,
            7: MainPageLocators.ANSWER_7,
            8: MainPageLocators.ANSWER_8
        }
        try:
            self.wait_for_element_visible(answers[answer_number], timeout=5)
            return True
        except:
            return False
