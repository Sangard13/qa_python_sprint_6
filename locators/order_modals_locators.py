from selenium.webdriver.common.by import By


class OrderModalsLocators:
    # Модальное окно подтверждения заказа
    CONFIRMATION_MODAL = (By.CLASS_NAME, "Order_Modal__YZ-d3")
    CONFIRMATION_TITLE = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")  # "Хотите оформить заказ?"
    CONFIRM_BUTTON = (By.XPATH, ".//button[text()='Да']")
    CANCEL_BUTTON = (By.XPATH, ".//button[text()='Нет']")

    # Модальное окно успешного заказа
    SUCCESS_MODAL = (By.CLASS_NAME, "Order_Modal__YZ-d3")
    SUCCESS_TITLE = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")  # "Заказ оформлен"
    SUCCESS_MESSAGE = (By.CLASS_NAME, "Order_Text__2broi")
    VIEW_STATUS_BUTTON = (By.XPATH, ".//button[text()='Посмотреть статус']")