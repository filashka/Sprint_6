from selenium.webdriver.common.by import By


class OrderPageLocators:
    """Локаторы страницы заказа самоката."""

    # --- Шаг 1: «Для кого самокат» ---
    FIRST_NAME_INPUT = (By.XPATH, ".//input[@placeholder='* Имя']")
    LAST_NAME_INPUT = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_FIELD = (By.CLASS_NAME, "select-search__input")
    PHONE_INPUT = (By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")

    # --- Выбор станции метро (выпадающий список) ---
    @staticmethod
    def metro_station_option(station_name):
        """Локатор опции станции метро по названию."""
        return By.XPATH, f".//div[@class='Order_Text__2broi' and text()='{station_name}']/parent::button"

    # --- Шаг 2: «Про аренду» ---
    DELIVERY_DATE_INPUT = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    RENT_TIME_DROPDOWN = (By.CLASS_NAME, "Dropdown-control")
    COMMENT_INPUT = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")

    @staticmethod
    def rent_time_option(label):
        """Локатор опции срока аренды по тексту."""
        return By.XPATH, f".//div[@class='Dropdown-option' and text()='{label}']"

    # Чекбоксы цвета самоката
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COLOR_LOCATORS = {
        "black": COLOR_BLACK,
        "grey": COLOR_GREY,
    }

    # --- Кнопки ---
    ORDER_BUTTON = (By.XPATH, ".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")
    CONFIRM_YES_BUTTON = (By.XPATH, ".//div[contains(@class, 'Order_Modal')]//button[text()='Да']")

    # --- Модальное окно успеха ---
    SUCCESS_MODAL_HEADER = (By.XPATH, ".//div[contains(@class, 'Order_ModalHeader')]")
    ORDER_COMPLETED_TEXT = (By.XPATH, ".//div[text()='Заказ оформлен']")
