from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import DoskaPageLocators, AdvLocators
from constants import DEFAULT_URL


class TestAdvertisement:
    def test_create_ad_unauthorized(self, driver):
        driver.get(DEFAULT_URL)

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.login_and_reg_button))
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(DoskaPageLocators.make_ad))
        driver.find_element(*DoskaPageLocators.make_ad).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.autorise_ad_warn))
        assert driver.find_element(*DoskaPageLocators.autorise_ad_warn).is_displayed()



    def test_create_ad_authorized(self, driver, registrated_no_logout):
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.profile_name))
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(DoskaPageLocators.make_ad))
        driver.find_element(*DoskaPageLocators.make_ad).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AdvLocators.name_form))
        driver.find_element(*AdvLocators.name_form).send_keys("Тестовое объявление")

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AdvLocators.price_form))
        driver.execute_script("arguments[0].scrollIntoView();", driver.find_element(*AdvLocators.price_form)) 
        driver.find_element(*AdvLocators.price_form).send_keys("100")

        driver.execute_script("arguments[0].scrollIntoView();", driver.find_elements(*AdvLocators.buttons_category)[0]) 
        driver.find_elements(*AdvLocators.buttons_category)[0].click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AdvLocators.buttons_category))
        driver.find_elements(*AdvLocators.buttons_category)[3].click()

        driver.execute_script("arguments[0].scrollIntoView();", driver.find_elements(*AdvLocators.buttons_city)[0]) 
        driver.find_elements(*AdvLocators.buttons_city)[0].click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AdvLocators.buttons_city))
        driver.find_elements(*AdvLocators.buttons_city)[3].click()

        driver.execute_script("arguments[0].scrollIntoView();", driver.find_element(*AdvLocators.description_form)) 
        driver.find_element(*AdvLocators.description_form).send_keys("Тестовое описание")

        driver.find_elements(*AdvLocators.radiobuttons_state)[1].click()

        driver.execute_script("arguments[0].scrollIntoView();", driver.find_element(*AdvLocators.publicate_button)) 
        driver.find_element(*AdvLocators.publicate_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AdvLocators.publicated_card))


        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(DoskaPageLocators.profile_avatar))
        driver.find_element(*DoskaPageLocators.profile_avatar).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AdvLocators.publicated_card))
        assert "Тестовое объявление" in driver.find_element(*AdvLocators.publicated_card).text
