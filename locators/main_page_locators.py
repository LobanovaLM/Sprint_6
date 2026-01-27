from selenium.webdriver.common.by import By


class MainPageLocators:
    BASE_URL = "https://qa-scooter.praktikum-services.ru/"
    # Локаторы для кнопок "Заказать"
    ORDER_BUTTON_TOP = (By.XPATH, ".//button[@class='Button_Button__ra12g']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, ".//button[@class='Button_Button__ra12g Button_Middle__1CSJM']")
    
    # Локаторы для логотипов
    SCOOTER_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    SCOOTER_IMG = (By.CLASS_NAME, "Home_Scooter__3YdJy")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
    # <div class="Home_Scooter__3YdJy" style="opacity: 0; transform: translateY(0px);"><img src="/assets/scooter.png" alt="Scooter blueprint"></div>
    
    # Локатор для FAQ секции
    FAQ_SECTION = (By.CLASS_NAME, "Home_FAQ__3uVm4")
    
    # Локатор для заголовка страницы
    PAGE_TITLE = (By.CLASS_NAME, "Home_Header__iJKdX")

    # Элементы страницы Дзена (для проверки)
    DZEN_LOGO = (By.XPATH, "//a[@href='/']")
    DZEN_SEARCH = (By.CSS_SELECTOR, "[data-testid='search-input']")
    DZEN_FEED = (By.CSS_SELECTOR, "[data-testid='feed']")