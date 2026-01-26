import pytest
import allure
from pages.main_pages import MainPage
from pages.order_pages import OrderPage


class TestOrderFlow:
    # Тестовые данные для позитивного сценария с параметризацией
    @pytest.fixture(params=[
        {
            "name": "Иван",
            "surname": "Иванов",
            "address": "Москва, ул. Тверская, д. 1",
            "station": "Лубянка",
            "phone": "+79991234567",
            "date": "20.12.2024",
            "period": "сутки",
            "color": "black",
            "comment": "Позвонить за час"
        },
        {
            "name": "Анна",
            "surname": "Петрова",
            "address": "Санкт-Петербург, Невский пр-т, д. 50",
            "station": "Сокольники",
            "phone": "+79997654321",
            "date": "25.12.2024",
            "period": "трое суток",
            "color": "grey",
            "comment": "Оставить у двери"
        },
        {
            "name": "Мария",
            "surname": "Сидорова",
            "address": "Казань, ул. Баумана, д. 10",
            "station": "Комсомольская",
            "phone": "+79995554433",
            "date": "30.12.2024",
            "period": "двое суток",
            "color": "black",
            "comment": ""
        }
    ])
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
            
            order_number = order_page.get_order_number()
            assert order_number is not None and order_number != "", \
                "Номер заказа не был получен"
    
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
            if order_button == "top":
                main_page.click_order_button_top()
            else:
                main_page.scroll_to_order_button_bottom()
                main_page.click_order_button_bottom()
        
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
            main_window = driver.current_window_handle
            initial_window_count = len(driver.window_handles)
        
        with allure.step("2. Кликаем на логотип Яндекс"):
            main_page.click_yandex_logo()
            
            # Ждем открытия нового окна
            import time
            time.sleep(2)
            
            new_window_count = len(driver.window_handles)
            assert new_window_count > initial_window_count, \
                "Новое окно не было открыто"
        
        with allure.step("3. Переключаемся на новое окно"):
            windows = driver.window_handles
            new_window = [window for window in windows if window != main_window][0]
            driver.switch_to.window(new_window)
            
            # Ждем загрузки страницы
            time.sleep(3)
        
        with allure.step("4. Проверяем, что открылся Дзен"):
            current_url = driver.current_url
            assert "dzen.ru" in current_url or "yandex.ru" in current_url, \
                f"Ожидался Дзен или Яндекс, получен URL: {current_url}"
        
        with allure.step("5. Закрываем новое окно и возвращаемся"):
            driver.close()
            driver.switch_to.window(main_window)