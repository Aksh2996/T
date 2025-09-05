import pytest
def test_6():
    from selenium import webdriver
    import time
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    options = webdriver.ChromeOptions()
    dr = webdriver.Chrome(options=options)
    dr.get("https://rahulshettyacademy.com/AutomationPractice/?utm_source=chatgpt.com")
    wait = WebDriverWait(dr, 10)
    dr.find_element(By.ID, "autocomplete").send_keys("In")
    india_option = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//li/div[text()='China']"))
    )
    india_option.click()
    time.sleep(2)