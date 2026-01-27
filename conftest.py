import pytest
import allure
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from pages.main_pages import MainPage


@pytest.fixture(scope="function")
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера
    """
    service = Service(GeckoDriverManager().install())
    options = webdriver.FirefoxOptions()
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    
    driver = webdriver.Firefox(service=service, options=options)
    driver.implicitly_wait(10)
    
    yield driver
    
    # Прикрепляем скриншот при падении теста
    if hasattr(pytest, "test_failed") and pytest.test_failed:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="screenshot_on_failure",
            attachment_type=allure.attachment_type.PNG
        )
    
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Хук для определения упавших тестов
    """
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        pytest.test_failed = True
    else:
        pytest.test_failed = False


@pytest.fixture
def setup(driver):
    """
    Фикстура для настройки тестовой среды
    """
    main_page = MainPage(driver)
    main_page.open()
    return main_page