from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


def test_21():
    from selenium import webdriver
    Option=Options()
    Option.add_argument("--incognito")
    dr=webdriver.Chrome(options=Option)
    dr.get("https://www.saucedemo.com/?utm_source=chatgpt.com")
    dr.find_element(By.XPATH,"//input[@placeholder='Username']").send_keys("standard_user")
    dr.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys("secret_sauce")
    dr.find_element(By.CSS_SELECTOR,"#login-button").click()
    dr.quit()