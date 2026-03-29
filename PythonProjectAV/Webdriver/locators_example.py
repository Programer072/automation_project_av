import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://google.com")
print("Title of the page is : ", driver.title)
# Wait for 5 seconds
time.sleep(5)