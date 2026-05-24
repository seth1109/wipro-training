from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.python.org")

driver.save_screenshot("python_homepage.png")

print("Screenshot Taken")

driver.quit()