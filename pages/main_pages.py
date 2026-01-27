from .base_pages import BasePage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC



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

    def get_response_logo(self):
        try:
            self.wait.until(
                EC.url_to_be(self.base_url)
            )      
            # Проверяем, что это действительно главная страница
            self.wait_for_logos()
            return True
                
        except Exception as e:
            raise AssertionError(f"Не удалось перейти на главную страницу через логотип Самоката: {e}")
    
        
    def wait_for_logos(self):
        self.find_element(self.locators.SCOOTER_IMG)

    def click_yandex_logo(self):
        self.click_element(self.locators.YANDEX_LOGO)
    
    def get_current_url(self):
        return self.driver.current_url
    
    def get_page_title(self):
        return self.get_element_text(self.locators.PAGE_TITLE)
    
    def scroll_to_faq_section(self):
        faq_section = self.find_element(self.locators.FAQ_SECTION)
        self.scroll_to_element(faq_section)

    def click_top_button(self, order_button):
        if order_button == "top":
            self.click_order_button_top()
        else:
            self.scroll_to_order_button_bottom()
            self.click_order_button_bottom()

    def is_new_window_opened(self):
        return len(self.driver.window_handles) > 1
    
    def is_in_new_window(self):
        return self.driver.current_window_handle != self.main_window_handle
    
    def is_dzen_url(self):
        self.wait.until(
           EC.presence_of_element_located(self.locators.DZEN_LOGO),
           message=f"Element with locator {self.locators.DZEN_LOGO} is not present in DOM")
        
        current_url = self.driver.current_url
        return "dzen.ru" in current_url

    def switch_to_main_window(self):
        main_window = self.driver.window_handles[0]
        self.driver.switch_to.window(main_window)
        return main_window
    
    def save_main_window(self):
        self.main_window_handle = self.driver.current_window_handle
    
    def switch_to_new_window(self):

        self.save_main_window()
        self.wait.until(lambda d: len(d.window_handles) > 1)
        
        windows = self.driver.window_handles
        new_window = [w for w in windows if w != self.main_window_handle][0]
        self.driver.switch_to.window(new_window)
    
    def close_current_window_and_switch_back(self):
        self.driver.close()
        self.driver.switch_to.window(self.main_window_handle)
    
    def is_in_original_window(self):
        return self.driver.current_window_handle == self.main_window_handle
    
    def is_page_loaded(self):
        try:
            return (
                self.is_element_displayed(self.locators.ORDER_BUTTON_TOP)
            )
        except:
            return False