from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "promtButton").click()

WebDriverWait(driver, 10).until(EC.alert_is_present())

prompt = driver.switch_to.alert

print("Prompt message:", prompt.text)

prompt.send_keys("Gul Lareb")

time.sleep(3)
prompt.accept()

result = driver.find_element(By.ID, "promptResult")

print("Prompt response:", result.text)
print("Name verified:", "Gul Lareb" in result.text)

time.sleep(5)
driver.quit()