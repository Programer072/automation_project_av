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
driver.get("https://www.yatra.com/?utm_source=google&utm_medium=search&utm_campaign=brand&_gcl&utm_source=google&utm_medium=cpc&utm_campaign=&gad_source=1&gad_campaignid=21579793373&gbraid=0AAAAAD4ZB-P92qeA5NN7z8tx4aB4r5fzd&gclid=Cj0KCQiA7-rMBhCFARIsAKnLKtANgOq_-ehk5awffRId--hJonTfPvS54pgifxo3uD4qhksaTpjrQWEaAl-tEALw_wcB")
print("Title of the page is : ", driver.title)
time.sleep(2)
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)