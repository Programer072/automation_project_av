import time

import pyautogui
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By



# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://the-internet.herokuapp.com/basic_auth")
print("Title of the page is : ", driver.title)
pyautogui.write("admin")
pyautogui.press("tab")
time.sleep(2)
pyautogui.write("admin")
time.sleep(2)
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)
