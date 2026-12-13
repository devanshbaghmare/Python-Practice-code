import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.DataFrame({
    'Year':[2007,2008,2009],
    'Sales':[20,30,40]

})


#Line plot
# sns.lineplot(data=data,x='Year',y='Sales')

#Bar plot
sns.barplot(data=data,x='Year',y='Sales')

#Histogram
# sns.histplot(data=data, x='Year', bins=10)

#Box plot
# sns.boxplot(data=data, x='Year', y='Sales')

#Violinplot
# sns.violinplot(data=data, x='Year', y='Sales')

# sns.scatterplot(data=data, x='Year', y='Sales')

#Heatmap
# sns.heatmap(data.corr(numeric_only=True), annot=True, cmap='coolwarm')

#Pair plot
# sns.pairplot(data)
plt.show()

plt.savefig('output.png')