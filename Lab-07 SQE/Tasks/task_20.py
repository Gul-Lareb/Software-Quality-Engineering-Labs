from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

phone = driver.find_element(By.ID, "userNumber")

phone.send_keys("abcdefghij")

submit = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].click();", submit)

print("Entered Value:", phone.get_attribute("value"))
print("Validation:", phone.get_property("validationMessage"))

print("Alphabetical Input Valid:", driver.execute_script(
    "return arguments[0].checkValidity();", phone
))

phone.clear()
phone.send_keys("0300123456")

print("Valid Phone Number:", phone.get_attribute("value"))
print("Numeric Input Valid:", driver.execute_script(
    "return arguments[0].checkValidity();", phone
))

time.sleep(5)
driver.quit()