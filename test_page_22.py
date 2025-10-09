import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_22():
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    options=Options()
    options.add_argument("--incognito")
    dr=webdriver.Chrome(options=options)
    dr.implicitly_wait(10)
    dr.get("https://www.amazon.com/")
    dr.find_element(By.CSS_SELECTOR,".a-button-text").click()
    dr.find_element(By.CSS_SELECTOR,"#twotabsearchtextbox").send_keys("iphone 15")
    dr.find_element(By.CSS_SELECTOR,"#nav-search-submit-button").click()
    dr.find_element(By.XPATH,"//h2/span[text()='Apple iPhone 15, 128GB, Black - Unlocked (Renewed)']").click()
    wait = WebDriverWait(dr, 10)
    element = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".a-button-input")))
    element.click()
    a=dr.find_element(By.ID,"acrCustomerReviewText").text
    b=dr.find_element(By.ID,"averageCustomerReviews").text
    print(a)
    print(b)