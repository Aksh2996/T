import pytest
def test_8():
    from selenium import webdriver
    import time

    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC, wait

    options = webdriver.ChromeOptions()
    dr = webdriver.Chrome(options=options)
    dr.get("https://rahulshettyacademy.com/AutomationPractice/?utm_source=chatgpt.com")
    dr.find_element(By.CSS_SELECTOR, "#name").send_keys("Akshay")
    dr.find_element(By.CSS_SELECTOR, "#alertbtn").click()
    alert = dr.switch_to.alert

    # Get alert text
    print("Alert text:", alert.text)

    # Accept the alert (Click OK)
    alert.accept()
    time.sleep(5)