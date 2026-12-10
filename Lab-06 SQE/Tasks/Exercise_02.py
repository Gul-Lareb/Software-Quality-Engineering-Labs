from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.google.com")

logo = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "#hplogo, img[alt='Google']")
    )
)

logo.screenshot("google_logo.png")

print("Element screenshot saved successfully.")

driver.quit()