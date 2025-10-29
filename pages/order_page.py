from .base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class OrderPage(BasePage):
    def wait_for_order_page_load(self):
        """Дождаться загрузки страницы заказа"""
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.NAME_INPUT)
        )

    def fill_personal_info(self, name, last_name, address, phone):
        """Заполнить первую страницу формы заказа"""
        self.input_text(OrderPageLocators.NAME_INPUT, name)
        self.input_text(OrderPageLocators.LAST_NAME_INPUT, last_name)
        self.input_text(OrderPageLocators.ADDRESS_INPUT, address)
        self.input_text(OrderPageLocators.PHONE_INPUT, phone)

        # Выбор станции метро
        self.click_element(OrderPageLocators.METRO_STATION_INPUT)

        # Ждем и выбираем первую станцию
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.METRO_STATION_OPTION)
        )
        metro_options = self.driver.find_elements(*OrderPageLocators.METRO_STATION_OPTION)
        if metro_options:
            metro_options[0].click()

    def click_next_button(self):
        """Нажать кнопку 'Далее'"""
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    def fill_rental_info(self, date, period_option="сутки", color="black", comment=""):
        """Заполнить вторую страницу формы заказа"""
        # Дата
        date_field = self.find_element(OrderPageLocators.DATE_INPUT)
        date_field.clear()
        date_field.send_keys(date)
        date_field.send_keys("\n")

        # Период аренды
        period_dropdown = self.find_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        period_dropdown.click()

        # Выбираем опцию
        period_xpath = f"//div[contains(@class, 'Dropdown-option') and text()='{period_option}']"
        period_option_element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, period_xpath))
        )
        period_option_element.click()

        # Цвет
        if color == "black":
            color_checkbox = self.find_element(OrderPageLocators.COLOR_BLACK_CHECKBOX)
            color_checkbox.click()
        elif color == "grey":
            color_checkbox = self.find_element(OrderPageLocators.COLOR_GREY_CHECKBOX)
            color_checkbox.click()

        # Комментарий
        if comment:
            comment_field = self.find_element(OrderPageLocators.COMMENT_INPUT)
            comment_field.clear()
            comment_field.send_keys(comment)

    def submit_order(self):
        """Отправить заказ (включая подтверждение) и вернуть успешное сообщение"""
        # Нажать "Заказать" - появляется окно подтверждения
        order_btn = self.find_element(OrderPageLocators.ORDER_BUTTON)
        order_btn.click()

        # Дождаться окна подтверждения и нажать "Да"
        confirm_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(OrderPageLocators.CONFIRM_ORDER_BUTTON)
        )
        confirm_button.click()

        # Дождаться успешного сообщения
        success_message = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(OrderPageLocators.SUCCESS_MESSAGE)
        )

        return success_message.text

    def get_success_message(self):
        """Получить текст успешного сообщения"""
        success_element = self.find_element(OrderPageLocators.SUCCESS_MESSAGE)
        return success_element.text

    def is_success_message_displayed(self):
        """Проверить, отображается ли сообщение об успехе"""
        try:
            self.wait_for_element_visible(OrderPageLocators.SUCCESS_MESSAGE, timeout=10)
            return True
        except:
            return False
