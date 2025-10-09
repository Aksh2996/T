import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_34():
    from selenium import webdriver
    from selenium.webdriver.common.by import By

    dr = webdriver.Chrome()
    dr.get("https://www.amazon.com/")
    dr.find_element(By.CSS_SELECTOR, ".a-button-text").click()
    dr.find_element(By.CSS_SELECTOR,".a-button").click()
    wait = WebDriverWait(dr, 20)
    text_elem = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h2[text()='See personalized recommendations']"))
    )
    print(text_elem.text)
    time.sleep(10)