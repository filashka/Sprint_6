import allure
from datetime import datetime, timedelta

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    @allure.step("Заполнить поле «Имя»: {first_name}")
    def set_first_name(self, first_name):
        self.send_keys(OrderPageLocators.FIRST_NAME_INPUT, first_name)

    @allure.step("Заполнить поле «Фамилия»: {last_name}")
    def set_last_name(self, last_name):
        self.send_keys(OrderPageLocators.LAST_NAME_INPUT, last_name)

    @allure.step("Заполнить поле «Адрес»: {address}")
    def set_address(self, address):
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, address)

    @allure.step("Выбрать станцию метро: {station_name}")
    def set_metro_station(self, station_name):
        self.click_element(OrderPageLocators.METRO_FIELD)
        self.send_keys(OrderPageLocators.METRO_FIELD, station_name)
        station_locator = OrderPageLocators.metro_station_option(station_name)
        self.click_element(station_locator)

    @allure.step("Заполнить поле «Телефон»: {phone}")
    def set_phone(self, phone):
        self.send_keys(OrderPageLocators.PHONE_INPUT, phone)

    @allure.step("Нажать кнопку «Далее»")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить шаг 1 формы заказа")
    def fill_step_one(self, first_name, last_name, address, metro_station, phone):
        self.set_first_name(first_name)
        self.set_last_name(last_name)
        self.set_address(address)
        self.set_metro_station(metro_station)
        self.set_phone(phone)
        self.click_next_button()

    @allure.step("Установить дату доставки: завтра")
    def set_delivery_date(self):
        tomorrow = (datetime.now() + timedelta(days=1)).strftime("%d.%m.%Y")
        self.send_keys(OrderPageLocators.DELIVERY_DATE_INPUT, tomorrow)
        # Нажимаем Enter для подтверждения даты в календаре
        from selenium.webdriver.common.keys import Keys
        self.find_element(OrderPageLocators.DELIVERY_DATE_INPUT).send_keys(Keys.ENTER)

    @allure.step("Выбрать срок аренды: {rent_time}")
    def set_rent_time(self, rent_time):
        self.click_element(OrderPageLocators.RENT_TIME_DROPDOWN)
        option_locator = OrderPageLocators.rent_time_option(rent_time)
        self.click_element(option_locator)

    @allure.step("Выбрать цвет самоката: {color}")
    def set_color(self, color):
        if color == "black":
            self.click_element(OrderPageLocators.COLOR_BLACK)
        elif color == "grey":
            self.click_element(OrderPageLocators.COLOR_GREY)

    @allure.step("Заполнить поле «Комментарий»: {comment}")
    def set_comment(self, comment):
        if comment:
            self.send_keys(OrderPageLocators.COMMENT_INPUT, comment)

    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Подтвердить заказ — нажать «Да»")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step("Заполнить шаг 2 формы заказа и подтвердить")
    def fill_step_two_and_confirm(self, rent_time, color, comment):
        self.set_delivery_date()
        self.set_rent_time(rent_time)
        self.set_color(color)
        self.set_comment(comment)
        self.click_order_button()
        self.confirm_order()

    @allure.step("Проверить, что отображается модальное окно «Заказ оформлен»")
    def is_order_completed(self):
        header = self.get_text(OrderPageLocators.SUCCESS_MODAL_HEADER)
        return "Заказ оформлен" in header
