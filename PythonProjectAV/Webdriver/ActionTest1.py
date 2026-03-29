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
driver.get("https://www.globalsqa.com/demo-site/draganddrop/")
time.sleep(10)
act = ActionChains(driver)
fr = driver.find_element(By.CSS_SELECTOR, "[class='demo-frame']")
driver._switch_to.frame(fr)
time.sleep(5)
source = driver.find_element(By.CSS_SELECTOR,"[alt='The chalet at the Green mountain lake']")
destination = driver.find_element(By.ID,"trash")

act.drag_and_drop(source,destination).perform()
