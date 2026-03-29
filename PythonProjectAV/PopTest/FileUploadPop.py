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
driver.get("https://www.naukri.com/")
print("Title of the page is : ", driver.title)
driver.find_element(By.XPATH,"//a[contains(text(),'Register')]").click()
time.sleep(2)
driver.find_element(By.XPATH,"//p[contains(text(),'I have work experience')]").click()
time.sleep(2)
driver.find_element(By.XPATH,"//button[contains(text(),'Upload Resume')]").click()
time.sleep(2)
pyautogui.write(r"C:\Users\vats.akansha\Desktop\Python-Workspace\Heloo.docx")
pyautogui.press("enter")
time.sleep(2)