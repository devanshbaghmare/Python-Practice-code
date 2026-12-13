import pandas as pd
import matplotlib.pyplot as plt

data={
    'Name':['Dev','Rahul','Aryan'],
    'Age':[19,20,21]
}
df = pd.DataFrame(data)
df.plot(x='Name',y='Age',kind='line')
plt.show()
df.plot(x='Name',y='Age',kind='bar')
plt.show()