from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import DoskaPageLocators


class TestLogin:
    def test_login(self, driver, registrated_no_logout):
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.logout_button))
        driver.find_element(*DoskaPageLocators.logout_button).click() 

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.login_and_reg_button))
        driver.find_element(*DoskaPageLocators.login_and_reg_button).click()
        driver.find_element(*DoskaPageLocators.email_form).send_keys(registrated_no_logout["email"])
        driver.find_element(*DoskaPageLocators.password_form).send_keys(registrated_no_logout["password"])
        driver.find_element(*DoskaPageLocators.login_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.profile_avatar))
        assert "User" in driver.find_element(*DoskaPageLocators.profile_name).text
