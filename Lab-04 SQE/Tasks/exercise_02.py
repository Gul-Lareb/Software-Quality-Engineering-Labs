from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

WebDriverWait(driver, 10).until(EC.alert_is_present())

confirm = driver.switch_to.alert

print("Confirm text:", confirm.text)

time.sleep(3)
confirm.dismiss()

result = driver.find_element(By.ID, "confirmResult")

print("Page result:", result.text)

time.sleep(5)
driver.quit()