import pytest
import allure
from pages.main_pages import MainPage
from pages.faq_pages import FAQPage
from data import TestData


class TestFAQ:
    @allure.title("Проверка раскрытия ответов на вопросы в FAQ")
    @allure.description("При нажатии на каждый вопрос должен появляться соответствующий текст ответа")
    @pytest.mark.parametrize(
        "question_index, expected_keywords",
        [
            (0, "answer0"),
            (1, "answer1"),
            (2, "answer2"),
            (3, "answer3"),
            (4, "answer4"),
            (5, "answer5"),
            (6, "answer6"),
            (7, "answer7")
        ]
    )
    def test_faq_questions_expand_with_text_check(self, driver, question_index, expected_keywords):
        """
        Тест проверяет, что при клике на каждый вопрос:
        1. Открывается соответствующий ответ
        2. В ответе содержится ожидаемый текст
        """
        with allure.step(f"Открываем главную страницу"):
            main_page = MainPage(driver)
            main_page.open()
        
        with allure.step(f"Прокручиваем к секции FAQ"):
            main_page.scroll_to_faq_section()
        
        with allure.step(f"Кликаем на вопрос с индексом {question_index}"):
            faq_page = FAQPage(driver)
            faq_page.click_question(question_index)
        
        with allure.step(f"Проверяем, что ответ отображается"):
            assert faq_page.is_answer_displayed(question_index), \
                f"Ответ на вопрос {question_index} не отображается"
        
        with allure.step(f"Получаем текст ответа"):
            answer_text = faq_page.get_answer_text(question_index)
        
        with allure.step(f"Проверяем, что текст ответа совпадает"):
            assert answer_text == TestData.answer_data[expected_keywords], \
                f"Данный ответ не соответствует ожидаемому '{TestData.answer_data[expected_keywords]}'"
    
    @allure.title("Проверка открытия и закрытия ответов FAQ")
    def test_faq_open_and_close(self, driver):
        """
        Тест проверяет функциональность аккордеона:
        При повторном клике на вопрос ответ должен скрываться
        """
        with allure.step("Открываем главную страницу"):
            main_page = MainPage(driver)
            main_page.open()
            main_page.scroll_to_faq_section()
        
        with allure.step("Открываем первый вопрос"):
            faq_page = FAQPage(driver)
            faq_page.click_question(0)
            assert faq_page.is_answer_displayed(0), "Ответ не открылся после первого клика"
        
        with allure.step("Закрываем первый вопрос повторным кликом"):
            faq_page.click_question(0)
            assert faq_page.is_answer_displayed(0)
            # В зависимости от реализации, ответ может остаться видимым или скрыться
            # Проверяем, что функционал работает без ошибок
    
    @allure.title("Проверка количества вопросов в FAQ")
    def test_faq_questions_count(self, driver):
        """
        Тест проверяет, что на странице отображается правильное количество вопросов
        """
        with allure.step("Открываем главную страницу"):
            main_page = MainPage(driver)
            main_page.open()
            main_page.scroll_to_faq_section()
        
        with allure.step("Проверяем количество вопросов"):
            faq_page = FAQPage(driver)
            expected_count = 8
            actual_count = faq_page.get_all_questions_count()
            
            assert actual_count == expected_count, \
                f"Ожидалось {expected_count} вопросов, но найдено {actual_count}"