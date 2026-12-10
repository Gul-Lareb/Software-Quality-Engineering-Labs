from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/dynamic-properties")

wait = WebDriverWait(driver, 15)

start = time.time()

btn = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

end = time.time()

btn.click()

print("Button clicked after it became clickable.")
print("Button enabled:", btn.is_enabled())
print("Time taken:", round(end - start, 2), "seconds")

elem = wait.until(
    EC.visibility_of_element_located((By.ID, "colorChange"))
)

print("Color change element visible:", elem.text)

btn2 = wait.until(
    EC.element_to_be_clickable((By.ID, "visibleAfter"))
)

btn2.click()
print("Visible After button clicked successfully.")

time.sleep(5)
driver.quit()