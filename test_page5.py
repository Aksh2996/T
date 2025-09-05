import pytest
def test_5():
    from selenium import webdriver
    import time
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    options = webdriver.ChromeOptions()
    dr = webdriver.Chrome(options=options)
    dr.get("https://the-internet.herokuapp.com/dropdown")
    dr.find_element(By.CSS_SELECTOR, "#dropdown").click()
    element = WebDriverWait(dr, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//option[@value='2']"))
    )
    element.click()
    time.sleep(2)