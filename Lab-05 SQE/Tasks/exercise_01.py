from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.implicitly_wait(10)

driver.get("https://demoqa.com/dynamic-properties")

start = time.time()

btn = driver.find_element(By.ID, "enableAfter")

end = time.time()

print("Button text:", btn.text)
print("Time taken:", round(end - start, 2), "seconds")
print("Button enabled:", btn.is_enabled())

time.sleep(5)
driver.quit()