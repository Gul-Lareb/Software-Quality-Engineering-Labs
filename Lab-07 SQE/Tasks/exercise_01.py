from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

submit_btn = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].click();", submit_btn)

time.sleep(1)

first_name = driver.find_element(By.ID, "firstName")
border_color = first_name.value_of_css_property("border-color")

print("Border Color:", border_color)
print("Validation Message:", first_name.get_property("validationMessage"))

time.sleep(5)
driver.quit()