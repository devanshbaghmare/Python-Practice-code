import pandas as pd

data= {
    'Name':['Dev','Ruhi','Riya'],
    'Age':[12,23,21],
    'Marks':[95,90,75],


}
df=pd.DataFrame(data)

print(df.sort_values(by='Marks'))

print("\n")
print(df.sort_values(by='Age'))
print("\n")

#in discending order
print(df.sort_values(by='Marks', ascending=False))