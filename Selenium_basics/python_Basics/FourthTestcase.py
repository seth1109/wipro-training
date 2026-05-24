[23:05, 24/05/2026] nIkki: from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://practicetestautomation.com/practice-test-login/")

username = driver.find_element(By.ID, "username")
password = driver.find_element(By.ID, "password")

username.send_keys("student")
password.send_keys("Password123")

login_btn = driver.find_element(By.ID, "submit")
login_btn.click()

time.sleep(3)

driver.quit()
[23:06, 24/05/2026] nIkki: from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

driver.get("https://www.globalsqa.com/demo-site/select-dropdown-menu/")

dropdown = Select(driver.find_element(By.TAG_NAME, "select"))

dropdown.select_by_visible_text("India")

time.sleep(3)

driver.quit()