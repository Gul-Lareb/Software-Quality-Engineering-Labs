from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

driver.find_element(By.ID, "firstName").send_keys("Gul")
driver.find_element(By.ID, "lastName").send_keys("Lareb")
driver.find_element(By.ID, "userEmail").send_keys("gul@gmail.com")

driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']").click()

driver.find_element(By.ID, "userNumber").send_keys("0300123456")

print("First Name:", driver.find_element(By.ID, "firstName").get_attribute("value"))
print("Last Name:", driver.find_element(By.ID, "lastName").get_attribute("value"))
print("Email:", driver.find_element(By.ID, "userEmail").get_attribute("value"))
print("Mobile:", driver.find_element(By.ID, "userNumber").get_attribute("value"))
print("Female Selected:", driver.find_element(By.ID, "gender-radio-2").is_selected())

time.sleep(5)
driver.quit()