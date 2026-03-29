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
driver.get("https://demo.automationtesting.in/Alerts.html")
print("Title of the page is : ", driver.title)
driver.find_element(By.XPATH,"//button[contains(text(),'click the button to display an  alert box:')]").click()
time.sleep(2)
driver.switch_to.alert.accept()

driver.find_element(By.XPATH,"//a[contains(text(),'Alert with OK & Cancel ')]").click()
time.sleep(2)
driver.find_element(By.XPATH,"//button[contains(text(),'click the button to display a confirm box ')]").click()
time.sleep(2)
driver.switch_to.alert.accept()

time.sleep(4)
driver.find_element(By.XPATH,"//a[contains(text(),'Alert with Textbox')]").click()
time.sleep(2)
driver.find_element(By.XPATH,"//button[contains(text(),'click the button to demonstrate the prompt box')]").click()

alert1=driver.switch_to.alert
alert1.send_keys("Akansha")

alert1.accept()