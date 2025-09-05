import time

import pytest
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def c():
   options=Options()
   options.add_argument("--incognito")
   dr=webdriver.Chrome(options=options)
   dr.maximize_window()
   yield dr
   print("finish")
   dr.quit()

def test_17(c):
   c.get("https://www.saucedemo.com/?utm_source=chatgpt.com")
   c.implicitly_wait(10)
   wai=WebDriverWait(c,10)
   locator=(By.ID,"user-name")
   username=wai.until(EC.visibility_of_element_located(locator))
   username.send_keys("locked_out_user")
   c.find_element(By.ID,"password").send_keys("secret_sauce")
   c.find_element(By.ID,"login-button").click()
   time.sleep(5)










