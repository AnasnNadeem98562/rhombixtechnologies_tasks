import pandas as pd

# Load dataset
df = pd.read_csv(r'E:/Internship Task\Task 1\train.csv')

# Show first 5 rows
#print(df.head())

# Basic info
#print(df.info()) 

#print(df.isnull().sum()) 

#print(df.duplicated().sum())

#print(df.dtypes)

df = df.drop_duplicates()

df = df.dropna() 

df.columns = df.columns.str.strip() 

df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')

df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%d/%m/%Y') 

print(df.isnull().sum())
print(df.duplicated().sum())
print(df.head()) 

df.to_csv("cleaned_data.csv", index=False)