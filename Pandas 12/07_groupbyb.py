import pandas as pd

import pandas as pd

data = {
    'Department': ['IT', 'HR', 'IT', 'HR'],
    'Age': [20, 25, 22, 30],
    'Salary': [20000, 30000, 40000, 35000]
}

df = pd.DataFrame(data)
print(df)

print('\n')
print(df.groupby('Department').mean(numeric_only=True))

#Column ka total
print(df['Age'].sum())