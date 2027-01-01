from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import DoskaPageLocators


class TestLogout:
    def test_logout(self, driver, registrated_no_logout):

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.logout_button))
        driver.find_element(*DoskaPageLocators.logout_button).click() 

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.login_and_reg_button))
        assert len(driver.find_elements(*DoskaPageLocators.profile_name)) == 0
        assert driver.find_element(*DoskaPageLocators.login_and_reg_button).is_displayed()
