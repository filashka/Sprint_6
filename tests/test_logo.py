import allure

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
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
        WebDriverWait(driver, 10).until(EC.url_contains(MainPageLocators.ORDER_PAGE_URL))

        # Нажать на логотип "Самокат"
        main_page.click_scooter_logo()
        WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL))

        assert driver.current_url == BASE_URL

    @allure.title("Клик по логотипу «Яндекс» открывает Дзен в новом окне")
    def test_click_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()

        # Запомнить текущее окно
        original_window = driver.current_window_handle

        # Нажать на логотип "Яндекс"
        main_page.click_yandex_logo()

        # Дождаться появления нового окна
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

        # Переключиться на новое окно
        for window_handle in driver.window_handles:
            if window_handle != original_window:
                driver.switch_to.window(window_handle)
                break

        # Дождаться загрузки страницы Яндекса
        WebDriverWait(driver, 10).until(EC.url_contains("ya.ru"))

        current_url = driver.current_url
        assert "ya.ru" in current_url
