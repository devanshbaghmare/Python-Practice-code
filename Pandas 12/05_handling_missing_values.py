import pandas as pd
data={
       'Name': ['Dev', 'Rahul', 'Aryan', 'Raj'],
    'Marks': [90, None, 75, None]
}
df=pd.DataFrame(data)
print(df)

print("\n")
#Missing row remove krna
print(df.dropna())

print("\n")
#Missing values replace krna 
print(df.fillna(0))


