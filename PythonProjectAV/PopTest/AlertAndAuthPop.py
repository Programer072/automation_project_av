import time

import pyautogui
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By



# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)
#op.add_argument("--disable-notifications")
prefs = {
    "profile.default_content_setting_values.notifications": 1
}

op.add_experimental_option("prefs", prefs)


# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://www.yatra.com/?utm_source=google&utm_medium=search&utm_campaign=brand&_gcl&utm_source=google&utm_medium=cpc&utm_campaign=&gad_source=1&gad_campaignid=21579793373&gbraid=0AAAAAD4ZB-MNLGxgarxe0lC12TNN7CDBV&gclid=CjwKCAiAzOXMBhASEiwAe14SaZ1Hxm6jNYNxLlY7RlrizHewSCYwITpsiSP7CWW21SoowXGmV71ULRoCalsQAvD_BwE")
print("Title of the page is : ", driver.title)
time.sleep(4)

