import pytest
def test_7():
    from selenium import webdriver
    import time
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC, wait
    options = webdriver.ChromeOptions()
    dr = webdriver.Chrome(options=options)
    dr.get("https://rahulshettyacademy.com/AutomationPractice/?utm_source=chatgpt.com")
    dr.find_element(By.CSS_SELECTOR, "#openwindow").click()
    time.sleep(5)





