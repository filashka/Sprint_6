import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data import BASE_URL


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open(self):
        self.open_page(BASE_URL)

    @allure.step("Закрыть баннер с куками")
    def accept_cookies(self):
        self.click_element(MainPageLocators.COOKIE_BUTTON)

    @allure.step("Прокрутить к FAQ-секции")
    def scroll_to_faq(self):
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)

    @allure.step("Кликнуть по вопросу FAQ с индексом {index}")
    def click_faq_question(self, index):
        locator = MainPageLocators.faq_question(index)
        self.scroll_to_element(locator)
        self.click_element(locator)

    @allure.step("Получить текст ответа FAQ с индексом {index}")
    def get_faq_answer_text(self, index):
        locator = MainPageLocators.faq_answer(index)
        return self.get_text(locator)

    @allure.step("Нажать кнопку «Заказать» в хедере")
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step("Прокрутить вниз и нажать кнопку «Заказать»")
    def click_order_button_bottom(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Нажать на логотип «Самокат»")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.LOGO_SCOOTER)

    @allure.step("Нажать на логотип «Яндекс»")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.LOGO_YANDEX)

    @allure.step("Дождаться перехода на страницу заказа")
    def wait_for_order_page(self):
        self.wait_for_url_contains(MainPageLocators.ORDER_PAGE_URL)

    @allure.step("Дождаться возврата на главную страницу")
    def wait_for_main_page(self):
        self.wait_for_url_to_be(BASE_URL)

    @allure.step("Переключиться на новое окно и получить URL")
    def switch_to_new_window_and_get_url(self, original_window):
        self.wait_for_number_of_windows(2)
        for window_handle in self.get_window_handles():
            if window_handle != original_window:
                self.switch_to_window(window_handle)
                break

