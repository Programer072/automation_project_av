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
driver.get("https://demoqa.com/select-menu")

time.sleep(2)
dd1=driver.find_element(By.ID,"cars")
sct=Select(dd1)
op= sct.options
print(len(op))
print(sct.is_multiple)

#for dropdown in op :
#    print(dropdown.text)
#    time.sleep(1)
#    dropdown.click()
#sct.deselect_all()
sct.select_by_index(0)
sct.select_by_index(1)
all_selected=sct.all_selected_options

for selected in all_selected :
    print(selected.text)
print("the first selected option is")