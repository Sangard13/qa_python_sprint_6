from .base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class OrderPage(BasePage):

    def fill_personal_info(self, name, last_name, address, metro_station, phone):
        """Заполнить первую страницу формы заказа"""
        # Используем базовые методы Selenium напрямую
        name_field = self.find_element(OrderPageLocators.NAME_INPUT)
        name_field.clear()
        name_field.send_keys(name)

        last_name_field = self.find_element(OrderPageLocators.LAST_NAME_INPUT)
        last_name_field.clear()
        last_name_field.send_keys(last_name)

        address_field = self.find_element(OrderPageLocators.ADDRESS_INPUT)
        address_field.clear()
        address_field.send_keys(address)

        phone_field = self.find_element(OrderPageLocators.PHONE_INPUT)
        phone_field.clear()
        phone_field.send_keys(phone)

        # Выбор станции метро
        metro_input = self.find_element(OrderPageLocators.METRO_STATION_INPUT)
        metro_input.click()

        # Ждем и выбираем первую станцию
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.METRO_STATION_OPTION)
        )
        metro_options = self.driver.find_elements(*OrderPageLocators.METRO_STATION_OPTION)
        if metro_options:
            metro_options[0].click()

    def click_next_button(self):
        """Нажать кнопку 'Далее'"""
        next_btn = self.find_element(OrderPageLocators.NEXT_BUTTON)
        next_btn.click()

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
        """Отправить заказ"""
        order_btn = self.find_element(OrderPageLocators.ORDER_BUTTON)
        order_btn.click()

        # Подтверждение
        confirm_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(OrderPageLocators.CONFIRM_ORDER_BUTTON)
        )
        confirm_btn.click()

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

    def wait_for_order_page_load(self):
        """Дождаться загрузки страницы заказа"""
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.NAME_INPUT)
        )