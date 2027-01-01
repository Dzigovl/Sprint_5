import random
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import DoskaPageLocators
from constants import DEFAULT_URL


class TestRegistration:
    def test_registration(self, driver):
        driver.get(DEFAULT_URL)
            
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.login_and_reg_button))
        driver.find_element(*DoskaPageLocators.login_and_reg_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.no_account_button))
        driver.find_element(*DoskaPageLocators.no_account_button).click()
                
        email_address = f"someemail{random.randint(100, 9999)}@mail.ru"
        password = f"somepassword{random.randint(100, 9999)}"
            
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.make_account_button))
        driver.find_element(*DoskaPageLocators.email_form).send_keys(email_address)
        driver.find_element(*DoskaPageLocators.password_form).send_keys(password)
        driver.find_element(*DoskaPageLocators.submit_password_form).send_keys(password)
        driver.find_element(*DoskaPageLocators.make_account_button).click() 
        
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.profile_avatar))
        assert "User" in driver.find_element(*DoskaPageLocators.profile_name).text
    

    def test_registration_wrong_email(self, driver):
        driver.get(DEFAULT_URL)

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.login_and_reg_button))
        driver.find_element(*DoskaPageLocators.login_and_reg_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.no_account_button))
        driver.find_element(*DoskaPageLocators.no_account_button).click()
        
        email_address = f"someemail{random.randint(100, 9999)}mail.ru"
        password = f"somepassword{random.randint(100, 9999)}"

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.make_account_button))
        driver.find_element(*DoskaPageLocators.email_form).send_keys(email_address)
        driver.find_element(*DoskaPageLocators.password_form).send_keys(password)
        driver.find_element(*DoskaPageLocators.submit_password_form).send_keys(password)
        driver.find_element(*DoskaPageLocators.make_account_button).click()    

        elements = driver.find_elements(*DoskaPageLocators.input_error_forms)
        
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.error_registration_text))
        for element in elements:
            assert "#ff6972" in element.value_of_css_property('border')
        assert driver.find_element(*DoskaPageLocators.error_registration_text).is_displayed()
        

    def test_registration_already_registrated(self, driver, registrated_no_logout):
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.logout_button))
        driver.find_element(*DoskaPageLocators.logout_button).click() 

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.login_and_reg_button))
        driver.find_element(*DoskaPageLocators.login_and_reg_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.no_account_button))
        driver.find_element(*DoskaPageLocators.no_account_button).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.make_account_button))
        driver.find_element(*DoskaPageLocators.email_form).send_keys(registrated_no_logout["email"])
        driver.find_element(*DoskaPageLocators.password_form).send_keys(registrated_no_logout["password"])
        driver.find_element(*DoskaPageLocators.submit_password_form).send_keys(registrated_no_logout["password"])
        driver.find_element(*DoskaPageLocators.make_account_button).click()

        elements = driver.find_elements(*DoskaPageLocators.input_error_forms)
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.error_registration_text))
        for element in elements:
            assert "#ff6972" in element.value_of_css_property('border')
        assert driver.find_element(*DoskaPageLocators.error_registration_text).is_displayed()
    