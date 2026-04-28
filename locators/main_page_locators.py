from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGO_SCOOTER = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    LOGO_YANDEX = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
    ORDER_BUTTON_TOP = (By.CLASS_NAME, "Button_Button__ra12g")

    ORDER_PAGE_URL = "/order"

    ORDER_BUTTON_BOTTOM = (By.XPATH, ".//div[contains(@class, 'Home_FinishButton')]//button")

    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")

    FAQ_SECTION = (By.CLASS_NAME, "Home_FourPart__1uthg")

    @staticmethod
    def faq_question(index):
        return By.ID, f"accordion__heading-{index}"

    @staticmethod
    def faq_answer(index):
        return By.ID, f"accordion__panel-{index}"
