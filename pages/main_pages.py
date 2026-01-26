from .base_pages import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()
    
    def click_order_button_top(self):
        self.click_element(self.locators.ORDER_BUTTON_TOP)
    
    def click_order_button_bottom(self):
        self.click_element(self.locators.ORDER_BUTTON_BOTTOM)
    
    def scroll_to_order_button_bottom(self):
        order_button = self.find_element(self.locators.ORDER_BUTTON_BOTTOM)
        self.scroll_to_element(order_button)
    
    def click_scooter_logo(self):
        self.click_element(self.locators.SCOOTER_LOGO)
    
    def click_yandex_logo(self):
        self.click_element(self.locators.YANDEX_LOGO)
    
    def get_current_url(self):
        return self.driver.current_url
    
    def get_page_title(self):
        return self.get_element_text(self.locators.PAGE_TITLE)
    
    def scroll_to_faq_section(self):
        faq_section = self.find_element(self.locators.FAQ_SECTION)
        self.scroll_to_element(faq_section)