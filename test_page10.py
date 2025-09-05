import pytest
def test_10():
    import time

    from selenium import webdriver
    import openpyxl
    from selenium.webdriver.common.by import By

    filepath = r"C:\Users\DELL\Downloads\download (59).xlsx"
    dr = webdriver.Chrome()
    dr.implicitly_wait(10)
    dr.get("https://rahulshettyacademy.com/upload-download-test/")
    dr.find_element(By.CSS_SELECTOR, ".button").click()
    bo = openpyxl.load_workbook(filepath)
    sheet = bo.active
    print(sheet.cell(row=1, column=1).value)
    print(sheet.cell(row=1, column=2).value)
    print(sheet.max_row)
    print(sheet.max_column)
    dic = {}
    for i in range(1, sheet.max_column + 1):
        if (sheet.cell(row=1, column=i).value) == "price":
            dic["col"] = i
    for j in range(1, sheet.max_row + 1):
        if (sheet.cell(row=j, column=2).value) == "Kivi":
            dic["row"] = j
    sheet.cell(row=dic["row"], column=dic["col"]).value = 900
    bo.save(filepath)
    dr.find_element(By.XPATH, "//input[@type='file']").send_keys(filepath)
    time.sleep(5)