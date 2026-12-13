import pandas as pd
data = pd.Series([80,90,75,95])
print(data)

print("\n")
#Series Indexing
print(data[0])

print("\n")
#Series Custom Indexing
marks = pd.Series(
    [20,30,40],
    index=['Rahul','Dev','Aryan']
)
print(marks)

print("\n")
#Accessing by name
print(marks['Dev'])

print("\n")
#Important Operation of Series
datas= pd.Series([10,20,30,40])

print(datas.sum()) #100
print(datas.mean()) #25.0
print(datas.max()) #40
print(datas.min()) #10