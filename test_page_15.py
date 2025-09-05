
from selenium.webdriver.support.ui import WebDriverWait


def test_15():
    import time

    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions as EC

    dr = webdriver.Chrome()
    dr.get("https://demo.automationtesting.in/?utm_source=chatgpt.com")
    dr.find_element(By.ID, "email").send_keys("aprakash270@gmail.com")
    dr.find_element(By.XPATH, "//a[@href='Register.html']/img").click()
    wait = WebDriverWait(dr, 15)
    first_name = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='First Name']"))
    )
    first_name.send_keys("Akshay")
    a=dr.find_elements(By.XPATH,"//input[@type='checkbox']")
    for i in a :
        i.click()
    dr.find_element(By.ID,"Skills").click()
    p="Android"
    j = wait.until(
        EC.visibility_of_element_located((By.XPATH,f"//option[@value='{p}']"))
    )
    j.click()

    time.sleep(5)