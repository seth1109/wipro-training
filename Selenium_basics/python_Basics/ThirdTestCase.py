from selenium import webdriver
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