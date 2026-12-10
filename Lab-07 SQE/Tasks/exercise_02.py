from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

email_field = driver.find_element(By.ID, "userEmail")
submit_btn = driver.find_element(By.ID, "submit")

invalid_emails = [
    "notanemail",
    "missing@",
    "@nodomain.com",
    "user@.com"
]

for email in invalid_emails:
    email_field.clear()
    email_field.send_keys(email)

    driver.execute_script("arguments[0].click();", submit_btn)

    message = email_field.get_property("validationMessage")

    print("Email:", email)
    print("Validation:", message)
    print()

email_field.clear()
email_field.send_keys("test@example.com")

print("Valid Email:", email_field.get_attribute("value"))
print("Email Valid:", driver.execute_script(
    "return arguments[0].checkValidity();", email_field
))

time.sleep(5)
driver.quit()