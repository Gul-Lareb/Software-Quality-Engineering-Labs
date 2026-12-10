from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")
other = driver.find_element(By.ID, "gender-radio-3")

driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()

print("After Selecting Male:")
print("Male:", male.is_selected())
print("Female:", female.is_selected())
print("Other:", other.is_selected())

driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']").click()

print("After Selecting Female:")
print("Male:", male.is_selected())
print("Female:", female.is_selected())
print("Other:", other.is_selected())

time.sleep(5)
driver.quit()