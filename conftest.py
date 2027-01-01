import pytest
import random
from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import DoskaPageLocators
from constants import DEFAULT_URL


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def registrated_no_logout(driver):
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

    return {"email": email_address, "password": password}
