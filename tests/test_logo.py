import allure

from pages.main_page import MainPage
from data import BASE_URL


@allure.feature("Навигация по логотипам")
class TestLogo:
    @allure.title("Клик по логотипу «Самокат» ведёт на главную страницу")
    def test_click_scooter_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()

        # Перейти на страницу заказа, чтобы потом вернуться через логотип
        main_page.click_order_button_top()
        main_page.wait_for_order_page()

        # Нажать на логотип "Самокат"
        main_page.click_scooter_logo()
        main_page.wait_for_main_page()

        assert main_page.get_current_url() == BASE_URL

    @allure.title("Клик по логотипу «Яндекс» открывает Дзен в новом окне")
    def test_click_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()

        # Запомнить текущее окно
        original_window = main_page.get_current_window_handle()

        # Нажать на логотип "Яндекс"
        main_page.click_yandex_logo()

        # Дождаться нового окна и переключиться на него
        main_page.switch_to_new_window_and_get_url(original_window)

        # Дождаться загрузки страницы Яндекса
        main_page.wait_for_url_contains("ya.ru")

        current_url = main_page.get_current_url()
        assert "ya.ru" in current_url
