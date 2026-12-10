from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

time.sleep(2)

dropdown = Select(driver.find_element(By.NAME, "my-select"))

# Select by visible text
dropdown.select_by_visible_text("One")
print("Selected by Text:", dropdown.first_selected_option.text)

# Select by index
dropdown.select_by_index(2)
print("Selected by Index:", dropdown.first_selected_option.text)

# Select by value
dropdown.select_by_value("3")
print("Selected by Value:", dropdown.first_selected_option.text)

time.sleep(5)
driver.quit()