import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_data.csv")

# Preview
print(df.head())

print("Mean:\n", df.mean(numeric_only=True))
print("Median:\n", df.median(numeric_only=True))
print("Max:\n", df.max(numeric_only=True))
print("Min:\n", df.min(numeric_only=True))

df.hist(figsize=(10,8))
plt.show()

plt.figure()
sns.boxplot(data=df)
plt.xticks(rotation=90)
plt.show() 

corr = df.corr(numeric_only=True)
print(corr)

plt.figure()
sns.heatmap(corr, annot=True)
plt.show() 

df['Category'].value_counts().plot(kind='bar')
plt.title("Category Count")
plt.show()

plt.hist(df['Sales'])
plt.title("Sales Distribution")
plt.show() 

plt.plot(df['Sales'])
plt.title("Sales Trend")
plt.show() 