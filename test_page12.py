import pytest


@pytest.fixture

def bro():
    from selenium import webdriver
    dr=webdriver.Chrome()
    dr.maximize_window()
    print("hello")
def test_page12(bro):
    bro.get("https://www.google.com/")