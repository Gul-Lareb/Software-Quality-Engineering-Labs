
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")

    title_before = driver.title
    print("Before Refresh:", title_before)
    time.sleep(2)

    driver.refresh()

    title_after = driver.title
    print("After Refresh:", title_after)

    if title_before == title_after:
        print("Title remained the same")
    else:
        print("Title changed")

    time.sleep(2)

finally:
    driver.quit()
