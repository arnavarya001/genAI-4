import pandas as pd

path = "/Users/arnavarya/Mirai/GenAi/python class 2/my_excel.xlsx"
df = pd.read_excel(path)
print(df)

# print(dir(df))

sheets = pd.read_excel(path, sheet_name=None)
print(sheets.keys())