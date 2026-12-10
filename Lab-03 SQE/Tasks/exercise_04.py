from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

time.sleep(2)

checkbox = driver.find_element(By.ID, "my-check-2")

initial_state = checkbox.is_selected()
print("Initial State:", initial_state)

checkbox.click()
time.sleep(2)
print("After First Click:", checkbox.is_selected())

checkbox.click()
time.sleep(2)
print("After Second Click:", checkbox.is_selected())

print("Original State Restored:", checkbox.is_selected() == initial_state)

time.sleep(5)
driver.quit()