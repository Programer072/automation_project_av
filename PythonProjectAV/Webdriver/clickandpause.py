import time
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://www.myntra.com/")
time.sleep(10)
act = ActionChains(driver)
k=driver.find_element(By.CSS_SELECTOR,'[data-reactid="179"]')
act.move_to_element(k).pause(2).perform()
time.sleep(10)
k_id=driver.find_element(By.XPATH,'//a[contains(@data-reactid, "219")]')
act.move_to_element(k_id).pause(5).click().perform()
time.sleep(10)