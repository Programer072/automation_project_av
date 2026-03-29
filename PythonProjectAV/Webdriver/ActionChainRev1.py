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
time.sleep(2)

action = ActionChains(driver)
menu = driver.find_element(By.CSS_SELECTOR,"a[data-reactid='499'][data-group='home']")
action.move_to_element(menu).pause(2).perform()
itemname=driver.find_element(By.XPATH,"(//a[normalize-space()='Table Lamps'])[1]")
itemname.click()
time.sleep(4)
#selected_element=driver.find_element(By.XPATH,"//img[@class='img-responsive'][@alt='FINARO Multicoloured Acrylic Quirky Abstract Shaped Table Lamp']")
#print(selected_element.location)
action.scroll
driver.quit()
