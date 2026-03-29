import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(3)
print("Title of the page is : ", driver.title)
#driver.find_element(By.CSS_SELECTOR, "[placeholder='Username']").send_keys("Admin")
#driver.find_element(By.CSS_SELECTOR, "[type='password']").send_keys("admin123")
#driver.find_element(By.CSS_SELECTOR, "[type='submit']").click()
print("The parent window id is ::",driver.current_window_handle)
driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc").click()

allid= driver.window_handles
driver.switch_to.window(allid[1])
print("The all windows ids are ::", allid)
print(driver.current_url)
driver.find_element(By.CSS_SELECTOR,"[placeholder='Your email address']").send_keys("test123@gmail.com")

#driver.quit()