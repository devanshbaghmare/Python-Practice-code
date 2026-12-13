import pandas as pd

df = pd.read_csv('data.csv')

print(df)

#Writing excel file
df.to_excel('output.xlsx', index=False)