import pytest
from selenium import webdriver
from pages.main_pages import MainPage


@pytest.fixture(scope="function")
def driver():
    """
    Простая фикстура для Firefox без webdriver-manager
    """

    options = webdriver.FirefoxOptions()
    driver = webdriver.Firefox(options=options)
    
    yield driver
    
    # Закрытие браузера после теста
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