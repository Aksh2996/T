import pytest
def test_9():
    from selenium import webdriver
    import time

    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    options = webdriver.ChromeOptions()
    dr = webdriver.Chrome(options=options)
    dr.get("https://demo.automationtesting.in/Frames.html?utm_source=chatgpt.com")
    dr.find_element(By.CSS_SELECTOR, "a[href='#Multiple']").click()

    wait = WebDriverWait(dr, 20)
    iframe = wait.until(
        EC.presence_of_element_located((By.XPATH, "//iframe[@src='MultipleFrames.html']"))
    )
    # Switch to that iframe
    dr.switch_to.frame(iframe)

    wait = WebDriverWait(dr, 20)
    iframe2 = wait.until(
        EC.presence_of_element_located((By.XPATH, "//iframe[@src='SingleFrame.html']"))
    )

    # Switch to that iframe
    dr.switch_to.frame(iframe2)
    input_box = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))
    )
    input_box.send_keys("Hello using src!")
    dr.switch_to.default_content()
    time.sleep(5)