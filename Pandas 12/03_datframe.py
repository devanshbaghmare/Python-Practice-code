import pandas as pd

data = {
    'Name':['Rahul','Dev','Aryan'],
    'Age':[22,19,21],
    'Marks':[85,90,75]
}
df=pd.DataFrame(data)
print(df)

print("\n")
#Important Methods Of DataFrame
print(df.head()) #Starting 5 rows

print("\n")
print(df.tail()) #Last 5 rows

print("\n")

print(df.info()) #Data ki im=nformation
print("\n")

print(df.describe()) #Numerical data ka summary
print("\n")

#DataFrame filtering
print(df[df['Marks']>80])

print("\n")
print(df[df['Age']>20])

print("\n")
print(df[df['Name']=='Dev'])
import pandas as pd

data = {
    'Name':['Rahul','Dev','Aryan'],
    'Age':[22,19,21],
    'Marks':[85,90,75]
}
df=pd.DataFrame(data)
print(df)

print("\n")
#Important Methods Of DataFrame
print(df.head()) #Starting 5 rows

print("\n")
print(df.tail()) #Last 5 rows

print("\n")

print(df.info()) #Data ki im=nformation
print("\n")

print(df.describe()) #Numerical data ka summary
print("\n")

#DataFrame filtering
print(df[df['Marks']>80])

print("\n")
print(df[df['Age']>20])

print("\n")

#loc[] used to access rows of the form of label
print(df.loc[2])



