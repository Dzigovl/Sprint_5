from selenium.webdriver.common.by import By


class DoskaPageLocators:
    login_and_reg_button = [By.XPATH, ".//button[text()='Вход и регистрация']"]
    login_button = [By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[@type='submit']"]
    no_account_button = [By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[@type='button']"]
    email_form = [By.NAME, "email"]
    password_form = [By.NAME, "password"]
    submit_password_form = [By.NAME, "submitPassword"]
    make_account_button = [By.XPATH, ".//div[@class='popUp_buttonRow__+W8JD']/button[@type='submit']"]
    profile_name = [By.CSS_SELECTOR, ".profileText"]
    profile_avatar = [By.CLASS_NAME, "svgSmall"]
    input_error_forms = [By.CLASS_NAME, "input_inputError__fLUP9"]
    error_registration_text = [By.XPATH, ".//div[@class='popUp_inputColumn__RgD8n']/div/span[text()='Ошибка']"]
    logout_button = [By.XPATH, ".//div[@class='columnSmall']/button"]
    make_ad = [By.XPATH, ".//button[text()='Разместить объявление']"]
    autorise_ad_warn = [By.XPATH, ".//form[@class='popUp_shell__LuyqR']/div[@class='popUp_titleRow__M7tGg']/h1[text()='Чтобы разместить объявление, авторизуйтесь']"]

class AdvLocators:
    name_form = [By.NAME, "name"]
    description_form = [By.XPATH, ".//form//textarea[@name='description']"]
    price_form = [By.NAME, "price"]
    buttons_category = [By.XPATH, ".//input[@name='category']/ancestor::div[@class='dropDownMenu_dropMenu__sBxhz']//button[@type='button']"]    
    buttons_city = [By.XPATH, ".//input[@name='city']/ancestor::div[@class='dropDownMenu_dropMenu__sBxhz']//button[@type='button']"]
    radiobuttons_state = [By.XPATH, ".//div[@class='createListing_inputRadio__ApFGD']/div/div"]
    publicate_button = [By.XPATH, ".//button[@type='submit']"]    
    publicated_card = [By.CLASS_NAME, "card"]
