import time
from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Create Chrome options object
op = Options()
op.add_experimental_option("detach", True)

# Launch Chrome browser
driver = webdriver.Chrome(options=op)
driver.maximize_window()
driver.get("https://infinite-scroll.com/demo/full-page/")
time.sleep(10)

act = ActionChains(driver)
while True :
    try :
        item1 = driver.find_element(By.XPATH,"//h2[normalize-space()='3b - Some CodePens']")
        act.scroll_from_origin(item1)
        break
    except:
        act.scroll_by_amount(0, 500).perform()
        time.sleep(1)


time.sleep(4)
driver.quit()


