import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_DATA_SET_1, ORDER_DATA_SET_2


@allure.feature("Заказ самоката")
class TestOrder:
    @allure.title("Заказ через верхнюю кнопку «Заказать»")
    @pytest.mark.parametrize("order_data", [ORDER_DATA_SET_1, ORDER_DATA_SET_2])
    def test_order_from_top_button(self, driver, order_data):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button_top()

        order_page = OrderPage(driver)
        order_page.fill_step_one(
            first_name=order_data["first_name"],
            last_name=order_data["last_name"],
            address=order_data["address"],
            metro_station=order_data["metro_station"],
            phone=order_data["phone"],
        )
        order_page.fill_step_two_and_confirm(
            rent_time=order_data["rent_time"],
            color=order_data["color"],
            comment=order_data["comment"],
        )

        assert order_page.is_order_completed()

    @allure.title("Заказ через нижнюю кнопку «Заказать»")
    @pytest.mark.parametrize("order_data", [ORDER_DATA_SET_1, ORDER_DATA_SET_2])
    def test_order_from_bottom_button(self, driver, order_data):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button_bottom()

        order_page = OrderPage(driver)
        order_page.fill_step_one(
            first_name=order_data["first_name"],
            last_name=order_data["last_name"],
            address=order_data["address"],
            metro_station=order_data["metro_station"],
            phone=order_data["phone"],
        )
        order_page.fill_step_two_and_confirm(
            rent_time=order_data["rent_time"],
            color=order_data["color"],
            comment=order_data["comment"],
        )

        assert order_page.is_order_completed()
