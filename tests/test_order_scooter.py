import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from test_data.order_data import OrderData


class TestOrderScooter:

    @pytest.mark.order
    @pytest.mark.parametrize("order_button_type,test_data", [
        ("header", OrderData.ORDER_1),
        ("footer", OrderData.ORDER_2)
    ])
    def test_complete_order_flow(self, driver, order_button_type, test_data):
        """Тест полного флоу заказа"""
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main_page()
            time.sleep(2)

        with allure.step(f"Нажать кнопку заказа ({order_button_type})"):
            if order_button_type == "header":
                main_page.click_header_order_button()
            else:
                # Прокрутить к нижней кнопке
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(1)
                main_page.click_footer_order_button()
            time.sleep(2)

        with allure.step("Заполнить форму заказа"):
            success_message = order_page.complete_order_flow(
                test_data['personal'],
                test_data['rent']
            )

        with allure.step("Проверить успешное оформление заказа"):
            print(f"Фактический текст: '{success_message}'")
            assert "Заказ оформлен" in success_message, (
                f"Ожидалось 'Заказ оформлен' в тексте, но получено: '{success_message}'"
            )