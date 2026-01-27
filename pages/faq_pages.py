from .base_pages import BasePage
from locators.faq_page_locators import FAQPageLocators


class FAQPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = FAQPageLocators()
    
    def get_question_element(self, index):
        return self.find_element(self.locators.QUESTIONS[index])
    
    def get_answer_element(self, index):
        return self.find_element(self.locators.ANSWERS[index])
    
    def click_question(self, index):
        question = self.get_question_element(index)
        self.scroll_to_element(question)
        self.wait_for_element_to_be_clickable(self.locators.QUESTIONS[index])
        question.click()
    
    def is_answer_displayed(self, index):
        answer = self.get_answer_element(index)
        return answer.is_displayed()
    
    def get_answer_text(self, index):
        answer = self.get_answer_element(index)
        return answer.text
    
    def get_all_questions_count(self):
        return len(self.locators.QUESTIONS)
    
    def scroll_to_faq_section(self):
        faq_container = self.find_element(self.locators.FAQ_CONTAINER)
        self.scroll_to_element(faq_container)