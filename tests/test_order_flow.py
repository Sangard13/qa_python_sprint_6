import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class TestOrderFlow:

    @allure.title("Позитивный сценарий заказа самоката")
    @allure.description("Проверка полного флоу заказа с разными точками входа")
    @pytest.mark.parametrize("order_button_type,test_data", [
        ("header", {
            "name": "Иван",
            "last_name": "Иванов",
            "address": "Москва, Красная площадь, 1",
            "phone": "+79991234567",
            "date": "25.12.2024",
            "period": "сутки",
            "color": "black",
            "comment": "Позвонить за час до доставки"
        }),
        ("footer", {
            "name": "Мария",
            "last_name": "Петрова",
            "address": "Санкт-Петербург, Невский проспект, 50",
            "phone": "+79997654321",
            "date": "30.12.2024",
            "period": "двое суток",
            "color": "grey",
            "comment": "Оставить у двери"
        })
    ])
    def test_successful_order_flow(self, driver, order_button_type, test_data):
        """Проверка полного флоу заказа самоката"""
        from pages.main_page import MainPage
        from pages.order_page import OrderPage

        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open()

        with allure.step(f"Нажать {order_button_type} кнопку заказа"):
            if order_button_type == "header":
                main_page.click_order_button_header()
            else:
                main_page.click_order_button_footer()

        with allure.step("Дождаться загрузки страницы заказа"):
            order_page.wait_for_order_page_load()

        with allure.step("Заполнить персональную информацию"):
            order_page.fill_personal_info(
                test_data["name"],
                test_data["last_name"],
                test_data["address"],
                test_data["phone"]
            )

        with allure.step("Перейти к следующему шагу"):
            order_page.click_next_button()

        with allure.step("Заполнить информацию об аренде"):
            order_page.fill_rental_info(
                test_data["date"],
                test_data["period"],
                test_data["color"],
                test_data["comment"]
            )

        with allure.step("Отправить и подтвердить заказ"):
            success_text = order_page.submit_order()

        with allure.step("Проверить успешное оформление заказа"):
            assert "заказ оформлен" in success_text.lower(), \
                f"Ожидалось сообщение об успешном заказе, но получено: '{success_text}'"

    @allure.title("Проверка отображения сообщения об успешном заказе")
    def test_success_message_displayed(self, driver):
        """Проверка что сообщение об успешном заказе отображается"""
        from pages.main_page import MainPage
        from pages.order_page import OrderPage

        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open()

        with allure.step("Нажать кнопку заказа в header"):
            main_page.click_order_button_header()

        with allure.step("Заполнить минимальную информацию для заказа"):
            order_page.wait_for_order_page_load()
            order_page.fill_personal_info(
                "Тест", "Тестов", "Тестовый адрес", "+79990000000"
            )
            order_page.click_next_button()
            order_page.fill_rental_info("25.12.2024", "сутки", "black", "тест")

        with allure.step("Отправить заказ"):
            order_page.submit_order()

        with allure.step("Проверить отображение успешного сообщения"):
            assert order_page.is_success_message_displayed(), \
                "Сообщение об успешном заказе не отображается"

        with allure.step("Проверить текст успешного сообщения"):
            success_text = order_page.get_success_message()
            assert len(success_text) > 0, "Текст успешного сообщения пустой"
            assert "заказ" in success_text.lower(), \
                f"Текст сообщения не содержит информацию о заказе: '{success_text}'"