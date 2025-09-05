import pytest
def test_1():
    import time
    from selenium import webdriver
    dr=webdriver.Chrome()
    dr.get("https://www.google.com/")
    time.sleep(2)

