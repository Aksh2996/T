import pytest
def test_11():
    import time

    import openpyxl
    from selenium import webdriver
    from selenium.webdriver.common.by import By

    dr = webdriver.Chrome()
    dr.implicitly_wait(10)
    path = r"C:\Users\DELL\Downloads\download (54).xlsx"
    bo = openpyxl.load_workbook(path)
    sh = bo.active
    print(sh.max_row)
    dr.get("https://rahulshettyacademy.com/upload-download-test/")
    sh.cell(row=2, column=2).value = "sdfsdfsfsdf"
    dic = {}
    for i in range(1, sh.max_column + 1):
        if (sh.cell(row=1, column=i).value) == "season":
            dic["col"] = i
    for j in range(1, sh.max_row + 1):
        for k in range(1, sh.max_column + 1):
            if (sh.cell(row=j, column=k).value) == "Orange":
                dic["row"] = j
    sh.cell(row=dic["row"], column=dic["col"]).value = "NAA"
    bo.save(path)
    dr.find_element(By.ID, "fileinput").send_keys(path)
    time.sleep(5)