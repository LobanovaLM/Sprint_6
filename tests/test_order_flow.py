import pytest
import allure
from pages.main_pages import MainPage
from pages.order_pages import OrderPage
from data import TestData


class TestOrderFlow:
    # Тестовые данные для позитивного сценария с параметризацией
    @pytest.fixture(params=TestData.ALL_ORDERS)

    def order_data(self, request):
        return request.param
    
    @allure.title("Заказ самоката через верхнюю кнопку")
    @allure.description("Позитивный сценарий заказа через верхнюю кнопку 'Заказать' с разными данными")
    def test_order_via_top_button(self, driver, order_data):
        """
        Тест проверяет полный флоу заказа самоката через верхнюю кнопку
        с параметризованными данными
        """
        with allure.step("1. Открываем главную страницу"):
            main_page = MainPage(driver)
            main_page.open()
        
        with allure.step("2. Нажимаем верхнюю кнопку 'Заказать'"):
            main_page.click_order_button_top()
        
        with allure.step("3. Заполняем первую страницу формы заказа"):
            order_page = OrderPage(driver)
            order_page.fill_order_form_first_page(
                order_data["name"],
                order_data["surname"],
                order_data["address"],
                order_data["station"],
                order_data["phone"]
            )
        
        with allure.step("4. Заполняем вторую страницу формы заказа"):
            order_page.fill_order_form_second_page(
                order_data["date"],
                order_data["period"],
                order_data["color"],
                order_data["comment"]
            )
        
        with allure.step("5. Подтверждаем заказ"):
            order_page.confirm_order()
        
        with allure.step("6. Проверяем успешное создание заказа"):
            assert order_page.is_success_modal_displayed(), \
                "Модальное окно успешного заказа не отображается"
    
    @allure.title("Заказ самоката через нижнюю кнопку")
    @allure.description("Позитивный сценарий заказа через нижнюю кнопку 'Заказать'")
    @pytest.mark.parametrize("order_button", ["top", "bottom"])
    def test_order_via_different_buttons(self, driver, order_button, order_data):
        """
        Тест проверяет заказ через разные точки входа (верхняя и нижняя кнопки)
        """
        with allure.step("1. Открываем главную страницу"):
            main_page = MainPage(driver)
            main_page.open()
        
        with allure.step(f"2. Нажимаем {'верхнюю' if order_button == 'top' else 'нижнюю'} кнопку 'Заказать'"):
            main_page.click_top_button(order_button)
        
        with allure.step("3. Заполняем форму заказа и подтверждаем"):
            order_page = OrderPage(driver)
            order_page.fill_order_form_first_page(
                order_data["name"],
                order_data["surname"],
                order_data["address"],
                order_data["station"],
                order_data["phone"]
            )
            
            order_page.fill_order_form_second_page(
                order_data["date"],
                order_data["period"],
                order_data["color"],
                order_data["comment"]
            )
            
            order_page.confirm_order()
        
        with allure.step("4. Проверяем успешный заказ"):
            assert order_page.is_success_modal_displayed(), \
                f"Заказ через {order_button} кнопку не был успешным"
    
    @allure.title("Переход на главную через логотип Самоката")
    def test_scooter_logo_redirect(self, driver):
        """
        Тест проверяет редирект на главную страницу при клике на логотип Самоката
        """
        with allure.step("1. Открываем главную страницу и переходим к заказу"):
            main_page = MainPage(driver)
            main_page.open()
            main_page.click_order_button_top()
        
        with allure.step("2. Проверяем, что мы на странице заказа"):
            assert "order" in main_page.get_current_url().lower() or \
                   "order" in main_page.get_page_title().lower(), \
                "Не удалось перейти на страницу заказа"
        
        with allure.step("3. Кликаем на логотип Самоката"):
            main_page.click_scooter_logo()
            main_page.get_response_logo()
        
        with allure.step("4. Проверяем, что вернулись на главную страницу"):
            current_url = main_page.get_current_url()
            assert current_url == main_page.base_url, \
                f"Ожидался URL {main_page.base_url}, получен {current_url}"
    
    @allure.title("Переход на Дзен через логотип Яндекс")
    def test_yandex_logo_redirect(self, driver):
        """
        Тест проверяет открытие главной страницы Дзена в новом окне
        при клике на логотип Яндекс
        """
        with allure.step("1. Открываем главную страницу"):
            main_page = MainPage(driver)
            main_page.open()
            
            # Сохраняем текущее окно
            main_page.save_main_window
        
        with allure.step("2. Кликаем на логотип Яндекс"):
            main_page.click_yandex_logo()
            
            assert main_page.is_new_window_opened(), \
                "Новое окно с Дзеном не было открыто"
        
        with allure.step("3. Переключаемся на новое окно"):
            main_page.switch_to_new_window()
            # Проверяем, что мы действительно переключились на новое окно
            assert main_page.is_in_new_window(), \
                "Не удалось переключиться на новое окно"
        
        with allure.step("4. Проверить, что открылась главная страница Дзена"):
            # Проверяем URL
            assert main_page.is_dzen_url(), \
                f"Ожидалась главная страница Дзена"
        
        with allure.step("5. Вернуться на главную страницу сервиса"):
            main_page.close_current_window_and_switch_back()
            
            # Проверяем, что вернулись в исходное окно
            assert main_page.is_in_original_window(), \
                "Не удалось вернуться в исходное окно"
            
            # Проверяем, что главная страница сервиса отображается
            assert main_page.is_page_loaded(), \
                "Главная страница сервиса не отображается после возвращения"