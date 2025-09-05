import pytest
def test_3():
    import time
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    dr = webdriver.Chrome(options=options)
    dr.get("https://www.saucedemo.com/?utm_source=chatgpt.com")
    dr.find_element(By.CSS_SELECTOR, "#user-name").send_keys("standard_user")
    dr.find_element(By.XPATH, "//input[@name='password']").send_keys("secret_sauce")
    dr.find_element(By.CSS_SELECTOR, ".submit-button").click()
    time.sleep(2)

