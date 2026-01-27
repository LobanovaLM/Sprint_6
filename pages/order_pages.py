from pages.base_pages import BasePage
from pages.main_pages import MainPage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC


class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderPageLocators()
        self.main_pages = MainPage(driver)
    
    def fill_order_form_first_page(self, name, surname, address, station, phone):
        # Заполняем поле Имя
        self.send_keys_to_element(self.locators.INPUT_NAME, name)
        
        # Заполняем поле Фамилия
        self.send_keys_to_element(self.locators.INPUT_SURNAME, surname)
        
        # Заполняем поле Адрес
        self.send_keys_to_element(self.locators.INPUT_ADDRESS, address)
        
        # Заполняем поле Телефон
        self.send_keys_to_element(self.locators.INPUT_PHONE, phone)
        
        # Выбор станции метро
        self.click_element(self.locators.INPUT_STATION)
        station_elements = self.find_elements(self.locators.STATION_ITEM)
        for element in station_elements:
            element.click()
            break
        
        # Нажатие кнопки "Далее"
        self.click_element(self.locators.NEXT_BUTTON)
    
    def fill_order_form_second_page(self, date, period, color, comment):

        # 1. Заполнение даты
        self._fill_date_field(date)
        
        # Выбор срока аренды
        self.click_element(self.locators.RENTAL)
        period_options = self.find_elements(self.locators.PERIOD_OPTION)
        for option in period_options:
            option.click()
            break
        
        # Выбор цвета
        self.select_color(color)
        
        # Заполнение комментария
        self.send_keys_to_element(self.locators.INPUT_COMMENT, comment)
        
        # Нажатие кнопки "Заказать"
        self.click_element(self.locators.ORDER_BUTTON)
    
    def confirm_order(self):
        self.click_element(self.locators.CONFIRM_BUTTON)
    
    def is_success_modal_displayed(self):
        return self.is_element_displayed(self.locators.SUCCESS_MODAL)
    
    def get_error_message(self):
        if self.is_element_displayed(self.locators.ERROR_MESSAGE):
            return self.get_element_text(self.locators.ERROR_MESSAGE)
        return None
    
    def _fill_date_field(self, date_str):
        self.send_keys_to_element(self.locators.INPUT_DATE, date_str)
        
        self._close_datepicker()

    def click_buttom_order_page(self):
        self.main_page.click_order_button
        self.wait.until(
                    EC.visibility_of_element_located(self.locators.INPUT_NAME)
                )

    def _close_datepicker(self):
        date_field = self.driver.find_element(*self.locators.INPUT_DATE)
        date_field.send_keys(Keys.ESCAPE)
    
    def select_color(self, color):
            # Проверяем, что цвет есть в словаре локаторов
        if color in self.locators.COLOR_LOCATORS:
            self.click_element(self.locators.COLOR_LOCATORS[color])
        else:
            raise ValueError(f"Неизвестный цвет: {color}. Доступные цвета: {list(self.locators.COLOR_LOCATORS.keys())}")