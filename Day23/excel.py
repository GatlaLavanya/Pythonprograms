from openpyxl import load_workbook
from selenium import webdriver
workbook = load_workbook("testdata.xlsx")
sheet=workbook.active
driver =webdriver.Chrome()
for row in sheet.iter_rows(min_rows=2, values_only=True):
    username,password=row
    driver.get("https://www.saucedemo.com/")
    driver.find_element("id","user-name").send_keys("standard_user")
    driver.find_element("id","password").send_keys("secret_sauce")
    driver.find_element("id","login-button").click()
    print("Testing:",username)
driver.quit()
