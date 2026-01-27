from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Локаторы для первой страницы заказа
    INPUT_NAME = (By.XPATH, ".//input[@placeholder='* Имя']")
    INPUT_SURNAME = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    INPUT_ADDRESS = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    INPUT_PHONE = (By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']")
    INPUT_STATION = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    STATION_ITEM = (By.XPATH, ".//li[@class='select-search__row']")
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")
    
    # Локаторы для второй страницы заказа
    INPUT_DATE = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
  
    RENTAL =  (By.XPATH, "//div[contains(@class, 'Dropdown-control')]")
    PERIOD_OPTION =  (By.XPATH, "//div[contains(@class, 'Dropdown-option')]")
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COLOR_LOCATORS = {
        "black": (By.ID, "black"),
        "grey": (By.ID, "grey"),
    }
    INPUT_COMMENT = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    
    # Локаторы для модального окна подтверждения
    CONFIRM_BUTTON = (By.XPATH, ".//button[text()='Да']")
    SUCCESS_MODAL = (By.CLASS_NAME, "Order_Modal__YZ-d3")
    SUCCESS_TITLE = (By.XPATH, ".//div[text()='Заказ оформлен']")
    ORDER_NUMBER = (By.CLASS_NAME, "Order_Text__2broi")
    
    # Локаторы для ошибок валидации
    ERROR_MESSAGE = (By.CLASS_NAME, "Input_ErrorMessage__3HvLz")