from selenium.webdriver.common.by import By


class MainLocators:
    # Кнопки заказа - более точные локаторы
    HEADER_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Header_Header')]//button[text()='Заказать']")
    FOOTER_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")

    # Логотипы
    SCOOTER_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")

    # Вопросы о важном
    QUESTION = (By.ID, "accordion__heading-{}")
    ANSWER = (By.ID, "accordion__panel-{}")

    # Заголовок страницы
    MAIN_TITLE = (By.CLASS_NAME, "Home_Header__iJKdX")

    # Cookie кнопка (если есть)
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")