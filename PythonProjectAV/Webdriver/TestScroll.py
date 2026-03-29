import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://www.globalsqa.com/demo-site/select-dropdown-menu/")
time.sleep(4)

drop=driver.find_element(By.TAG_NAME,"select")

sct=Select(drop)

print(sct.is_multiple)

opt=sct.options
print(len(opt))
for country_name in opt:
    print(country_name.text)

driver.quit()