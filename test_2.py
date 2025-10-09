import pytest
from selenium.webdriver.common.by import By


def test_1():
    import time
    from selenium import webdriver
    dr=webdriver.Chrome()
    dr.get("https://rahulshettyacademy.com/AutomationPractice/")
    a=dr.find_element(By.XPATH,"//td[text()='Alex']")
    print(a.text)
    time.sleep(2)

