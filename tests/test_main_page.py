import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestMainPage:

    @allure.title("Проверка перехода по логотипу Самоката")
    def test_scooter_logo_redirect(self, driver):
        """Проверка что клик по логотипу Самоката ведет на главную страницу"""
        from pages.main_page import MainPage

        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open()
            initial_url = driver.current_url

        with allure.step("Нажать на логотип Самоката"):
            main_page.click_scooter_logo()

        with allure.step("Проверить что остались на главной странице"):
            current_url = driver.current_url
            assert current_url == initial_url or "qa-scooter" in current_url, \
                f"Клик по логотипу Самоката привел на неожиданную страницу: {current_url}"

    @allure.title("Проверка перехода по логотипу Яндекса")
    def test_yandex_logo_redirect(self, driver):
        """Проверка что клик по логотипу Яндекса открывает Дзен в новом окне"""
        from pages.main_page import MainPage

        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open()

        with allure.step("Сохранить идентификатор текущего окна"):
            main_window = driver.current_window_handle

        with allure.step("Нажать на логотип Яндекса"):
            main_page.click_yandex_logo()

        with allure.step("Ожидать открытия нового окна"):
            WebDriverWait(driver, 10).until(
                lambda d: len(d.window_handles) > 1
            )

        with allure.step("Переключиться на новое окно"):
            new_window = [window for window in driver.window_handles if window != main_window][0]
            driver.switch_to.window(new_window)

        with allure.step("Проверить что открылась страница Дзена"):
            WebDriverWait(driver, 10).until(
                lambda d: "dzen.ru" in d.current_url or "yandex.ru" in d.current_url
            )
            current_url = driver.current_url
            assert "dzen.ru" in current_url or "yandex.ru" in current_url, \
                f"Не произошел редирект на Дзен/Яндекс. Текущий URL: {current_url}"

        with allure.step("Закрыть новое окно и вернуться к основному"):
            driver.close()
            driver.switch_to.window(main_window)

    @allure.title("Проверка доступности обеих кнопок заказа")
    def test_both_order_buttons_available(self, driver):
        """Проверка что обе кнопки заказа доступны для клика"""
        from pages.main_page import MainPage

        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open()

        with allure.step("Проверить доступность верхней кнопки заказа"):
            # Метод click_order_button_header выбросит исключение если кнопка не доступна
            try:
                main_page.click_order_button_header()
                # Если успешно кликнули, возвращаемся назад
                driver.back()
                main_page.open()
            except Exception as e:
                pytest.fail(f"Верхняя кнопка заказа не доступна: {e}")

        with allure.step("Проверить доступность нижней кнопки заказа"):
            try:
                main_page.click_order_button_footer()
            except Exception as e:
                pytest.fail(f"Нижняя кнопка заказа не доступна: {e}")