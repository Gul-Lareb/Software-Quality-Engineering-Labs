from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

submit = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].click();", submit)

fields = ["firstName", "lastName", "gender-radio-1", "userNumber"]

for field_id in fields:
    field = driver.find_element(By.ID, field_id)

    message = field.get_property("validationMessage")

    valid = driver.execute_script(
        "return arguments[0].checkValidity();", field
    )

    print(field_id, ":", message)
    print("Field Valid:", valid)

time.sleep(5)
driver.quit()