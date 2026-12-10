from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib.parse import quote
import time

driver = webdriver.Chrome()
driver.maximize_window()

html = """
<html>
<body>

<h2>Registration Form</h2>

<form>
    Password:
    <input type="password" id="password" required>

    <br><br>

    Confirm Password:
    <input type="password" id="confirmPassword" required
    oninput="this.setCustomValidity(
        this.value != document.getElementById('password').value
        ? 'Passwords do not match' : '')">

    <br><br>

    <button type="submit" id="submit">Register</button>
</form>

</body>
</html>
"""

driver.get("data:text/html;charset=utf-8," + quote(html))

password = driver.find_element(By.ID, "password")
confirm = driver.find_element(By.ID, "confirmPassword")

password.send_keys("Password123")
confirm.send_keys("Password456")

driver.find_element(By.ID, "submit").click()

print("Validation:", confirm.get_property("validationMessage"))

print("Passwords Match:", driver.execute_script(
    "return arguments[0].checkValidity();", confirm
))

time.sleep(5)
driver.quit()