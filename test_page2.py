import pytest
def test_2():
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service

    ser = Service(r"C:\Users\DELL\OneDrive\Desktop\drivers\msedgedriver.exe")
    dr = webdriver.Edge(service=ser)
    dr.get("https://www.google.com/")
