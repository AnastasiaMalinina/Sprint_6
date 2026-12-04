from selenium.webdriver.common.by import By

class OrderLocators:
    NAME_ORDER_INPUT = [By.CSS_SELECTOR, 'input[placeholder="* Имя"]']
    SURNAME_ORDER_INPUT = [By.CSS_SELECTOR, 'input[placeholder="* Фамилия"]']
    ADDRESS_ORDER_INPUT = [By.CSS_SELECTOR, 'input[placeholder="* Адрес: куда привезти заказ"]']
    METRO_ORDER_PLACEHOLDER = [By.CSS_SELECTOR, 'input[placeholder="* Станция метро"]']
    STATION_ORDER_DROPDOWN = [By.XPATH, '//button[contains(@class, "Order_SelectOption")]']
    PHONE_ORDER_INPUT = [By.CSS_SELECTOR, 'input[placeholder="* Телефон: на него позвонит курьер"]']
    NEXT_ORDER_BUTTON = [By.XPATH, '//button[text() = "Далее"]']
    DATE_ORDER_TITLE = [By.CSS_SELECTOR, 'input[placeholder="* Когда привезти самокат"]']
    DATE_ORDER_DATEPICKER = [By.CSS_SELECTOR, '.react-datepicker__day[aria-disabled="false"]']
    RENT_PERIOD_ORDER_TITLE = [By.CLASS_NAME, 'Dropdown-placeholder']
    RENT_PERIOD_DROPDOWN = [By.CLASS_NAME, 'Dropdown-option']
    COLOUR_ORDER_TITLE = [By.CLASS_NAME, 'Order_Title__3EKne']
    COLOUR_ORDER_CHECKBOX = [By.CLASS_NAME, 'Checkbox_Label__3wxSf']
    COMMENT_ORDER_INPUT = [By.CSS_SELECTOR, 'input[placeholder="Комментарий для курьера"]']
    ORDER_BUTTON = [By.CSS_SELECTOR, 'button.Button_Button__ra12g.Button_Middle__1CSJM:not(.Button_Inverted__3IF-i)']
    YES_ORDER_BUTTON = [By.XPATH, '//button[text()="Да"]']
    SUCCESS_ORDER_MESSAGE = [By.CLASS_NAME, 'Order_ModalHeader__3FDaJ']
    ORDER_STATUS_BUTTON = [By.XPATH, '//button[text()="Посмотреть статус"]']
    