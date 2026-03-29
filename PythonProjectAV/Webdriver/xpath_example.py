import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://www.myntra.com/")
print("Title of the page is : ", driver.title)
# Wait for 5 seconds
time.sleep(5)

search = driver.find_element(By.XPATH, "//input[@class='desktop-searchBar']")

search.send_keys("bags")
time.sleep(2)
#search.send_keys(Keys.RETURN)

sugg=driver.find_elements(By.XPATH, "//li[@class='desktop-suggestion null']")
print(len(sugg))
for element in sugg:
    print(element.text)
sugg[8].click()

bgs= driver.find_elements(By.XPATH, "//img[@class='img-responsive']")
print(len(bgs))
for ele in bgs:
    print(ele.text)
bgs[0].click()

wid= driver.window_handles
driver.switch_to.window(wid[1])
time.sleep(4)
driver.find_element(By.XPATH, "//div[text()='ADD TO BAG']").click()
time.sleep(3)
driver.find_element(By.XPATH, "//span[text()='GO TO BAG']").click()

time.sleep(4)
driver.quit()


