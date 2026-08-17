#inorder to work with an excel workbook or a spreed sheet we should use a python plugin - openpyxl
#how to install - pip install openpyxl

#how to read a cell using row and column numbers
import openpyxl

from Introduction.day1 import name

work_book = openpyxl.load_workbook("C:\\Users\\RACHANA\\OneDrive\\Desktop\\Book1.xlsx")
sheet = work_book["Sheet1"]
value1 = sheet.cell(row=1,column=2).value
print(value1)

#iterate through all rows
for row in sheet.iter_rows():
    for cell in row:
        print(cell.value)

#if you want row as values
for row in sheet.iter_rows(values_only=True):
    print(row)

#iterate row by row
for row in sheet.iter_rows(values_only=True):
    name = row[0]
    mark = row[1]
    print(name,mark)