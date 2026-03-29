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
driver.get("https://regression.myresman.com/")
print("Title of the page is : ", driver.title)

uid=driver.find_element(By.CSS_SELECTOR,"#Username")
uid.send_keys("regvts")
pid=driver.find_element(By.CSS_SELECTOR,"#Password")
pid.send_keys("tester2")
signin=driver.find_element(By.XPATH,"//button[contains(text(),'Sign in')]")
signin.click()
time.sleep(5)

advisor= driver.find_element(By.CSS_SELECTOR,"#CloseAdvisor")
advisor.click()
Tools=driver.find_element(By.XPATH,"//span[contains(text(),' Tools ')]")
Tools.click()
time.sleep(2)
letter1=driver.find_element(By.XPATH,"//a[contains(text(),'Form Letters')]")
time.sleep(2)
letter1.click()
property1=driver.find_element(By.CSS_SELECTOR,"#PropertyIDInput")
time.sleep(3)
property1.send_keys("Village on the Harbor")

