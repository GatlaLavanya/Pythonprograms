from openpyxl import load_workbook
def get_login_data():
    workbook = load_workbook("testdata/testdata.xlsx")
    sheet = workbook.active
    data=[]
    for row in sheet.iter_rows(min_row=2,values_only=True):
        username=row[0]
        password=row[1]
        expected=row[2]
        data.append((username,password,expected))
        return data