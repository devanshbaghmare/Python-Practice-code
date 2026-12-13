import pandas as pd

df1=pd.DataFrame({
    'ID':[1,2,3],
    'Name':['Dev','Rahul','Aryan']
})
df2=pd.DataFrame({
    'ID':[1,2,3],
    'Marks':[90,85,75]
})

result=pd.merge(df1,df2,on='ID')
print(result)

print("\n")
left=pd.merge(df1,df2,how='left')
print(left)
