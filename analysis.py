import pandas as pd

df = pd.read_csv("data/StudentPerformanceFactors.csv")

print(df.head())        
print(df.shape)         
print(df.dtypes)        
print(df.isna().sum())  
# All three columns are text (categories), so mean or median cannot be used.
# Only about 1% of each column is missing, so we fill with the mode
# (the most common value) to keep all the rows.

# Teacher_Quality:  78  missing values     
df["Teacher_Quality"] = df["Teacher_Quality"].fillna(df["Teacher_Quality"].mode()[0])
# Parental_Education_Level: 90  missing values
df["Parental_Education_Level"] = df["Parental_Education_Level"].fillna(df["Parental_Education_Level"].mode()[0])
# Distance_from_Home: 67  missing values
df["Distance_from_Home"] = df["Distance_from_Home"].fillna(df["Distance_from_Home"].mode()[0])
print(df.isna().sum())
 