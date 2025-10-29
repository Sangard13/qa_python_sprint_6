from selenium.webdriver.common.by import By


class OrderSecondPageLocators:
    # Поля формы
    DATE_FIELD = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, ".//div[text()='* Срок аренды']")
    COMMENT_FIELD = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")

    # Опции аренды
    RENTAL_PERIOD_OPTION = (By.XPATH, ".//div[text()='{}']")

    # Цвета самоката
    BLACK_CHECKBOX = (By.ID, "black")
    GREY_CHECKBOX = (By.ID, "grey")

    # Кнопки
    ORDER_BUTTON = (By.XPATH, ".//button[contains(@class, 'Button_Middle') and text()='Заказать']")
    BACK_BUTTON = (By.XPATH, ".//button[text()='Назад']")