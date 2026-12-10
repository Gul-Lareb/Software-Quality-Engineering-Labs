
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    driver.get("https://www.google.com")
    print("First Title:", driver.title)
    print("First URL:", driver.current_url)
    time.sleep(2)

    driver.get("https://www.wikipedia.org")
    print("Second Title:", driver.title)
    print("Second URL:", driver.current_url)
    time.sleep(2)

    driver.back()
    print("After Back:", driver.title)
    time.sleep(2)

    driver.forward()
    print("After Forward:", driver.title)
    time.sleep(2)

    driver.refresh()
    print("After Refresh:", driver.title)
    time.sleep(2)

finally:
    driver.quit()
