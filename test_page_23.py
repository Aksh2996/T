import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


def test_113():
    from selenium import webdriver
    dr=webdriver.Chrome()
    dr.get("https://practice.expandtesting.com/drag-and-drop?utm_source=chatgpt.com")
    dr.maximize_window()
    drag=dr.find_element(By.CSS_SELECTOR,"#column-a")
    drop=dr.find_element(By.CSS_SELECTOR,"#column-b")
    actions = ActionChains(dr)
    actions.drag_and_drop(drag, drop).perform()
    time.sleep(3)
    assert drop.text=='A',"failed"
    dr.quit()

