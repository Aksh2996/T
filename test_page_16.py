import pytest
import json

from selenium.webdriver.chrome.options import Options


def data():
    with open("b.json") as d:
        lata=json.load(d)
        return lata
@pytest.mark.parametrize("p",data())
def test_16(p):
    import time

    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC

    optiond=Options()
    optiond.add_argument("--incognito")


    dr = webdriver.Chrome(options=optiond)
    dr.get("https://demo.automationtesting.in/?utm_source=chatgpt.com")
    dr.find_element(By.ID, "email").send_keys(p["email"])
    dr.find_element(By.XPATH, "//a[@href='Register.html']/img").click()