import json

import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def d():
    with open("a.json") as o:
        k=json.load(o)
        return k
@pytest.mark.parametrize("m",d())
def test_14(m):
    import time
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    dr = webdriver.Chrome()
    dr.get("https://testpages.eviltester.com/styled/basic-html-form-test.html")
    dr.maximize_window()
    dr.implicitly_wait(10)
    dr.find_element(By.XPATH, "//input[@name='username']").send_keys(m["name"])
    dr.find_element(By.XPATH, "//input[@type='password']").send_keys(m["password"])
    dr.find_element(By.CSS_SELECTOR, "textarea[name='comments']").send_keys("akshay")
    dr.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(
        r"C:\Users\DELL\OneDrive\Documents\Pictures\Madhu\_34A6194.JPG")
    a = dr.find_elements(By.XPATH, "//input[@type='checkbox']")
    for i in a:
        i.click()
        i.click()
    dr.find_element(By.XPATH,"//option[@value='ms3']").click()
    dr.find_element(By.XPATH,"//select[@name='dropdown']").click()
    wait = WebDriverWait(dr, 10)
    wait.until(
        EC.visibility_of_element_located((By.XPATH, "//select[@name='dropdown']/option"))
    )
    dr.find_element(By.XPATH,"//option[@value='dd6']").click()
    dr.find_element(By.XPATH,"//input[@type='submit']").click()
    time.sleep(10)