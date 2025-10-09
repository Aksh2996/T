from selenium.webdriver.common.by import By


def test_t():
    import time
    from selenium import webdriver
    dr=webdriver.Chrome()
    dr.get("https://www.flipkart.com/")
    dr.find_element(By.CSS_SELECTOR,".Pke_EE").send_keys("mobiles")
    dr.implicitly_wait(10)
    #dr.find_element(By.XPATH,"//span[text()='mobiles']").click()
    dr.find_element(By.XPATH,"//div[text()=' motorola']").click()
    dr.execute_script("window.scrollBy(0, 1000);")
    element=dr.find_element(By.XPATH,"//div[text()='Motorola g45 5G (Pantone Moss, 128 GB)']")
    dr.execute_script("arguments[0].scrollIntoView();", element)
    time.sleep(5)
