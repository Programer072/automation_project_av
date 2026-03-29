import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://regression.myresman.com")
print("Title of the page is : ", driver.title)
# Wait for 5 seconds
time.sleep(5)
username=driver.find_element(By.CSS_SELECTOR,'input#Username')
username.send_keys("shipraregadmin")
time.sleep(2)
password=driver.find_element(By.CSS_SELECTOR,'input#Password')
password.send_keys("tester2")
time.sleep(2)
signin=driver.find_element(By.XPATH,"//button[normalize-space()='Sign in']")
signin.click()
Advisor=driver.find_element(By.CSS_SELECTOR,'#CloseAdvisor')
Advisor.click()
time.sleep(3)
Accounts=driver.find_element(By.XPATH,"//a[contains(@data-target,'#submenu-accounts')]")
Accounts.click()
time.sleep(3)

driver.quit()

