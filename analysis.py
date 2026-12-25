import pandas as pd
import numpy as np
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

#  Select rows and columns using loc and iloc
print("\nloc sample (rows 0-4, selected columns):")
print(df.loc[0:4, ["Hours_Studied", "Attendance", "Exam_Score"]])
print("\niloc sample (first 5 rows, first 4 columns):")
print(df.iloc[0:5, 0:4])

#  Filter rows using a condition on at least two columns
high_effort_high_score = df[(df["Hours_Studied"] >= 20) &(df["Attendance"] >= 85)]
print("\nFiltered rows count:")
print(len(high_effort_high_score))

#  Create a new column
df["Score_Per_Study_Hour"] = (df["Exam_Score"] / df["Hours_Studied"].replace(0, pd.NA))

#  Sort data and show top 5 rows
top_5_efficiency = df.sort_values(by="Score_Per_Study_Hour",ascending=False).head(5)
print("\nTop 5 rows by Score_Per_Study_Hour:")
print(top_5_efficiency[["Hours_Studied", "Attendance", "Exam_Score", "Score_Per_Study_Hour"]])

#  Group data and calculate mean and count
grouped_summary = df.groupby("Teacher_Quality")["Exam_Score"].agg(["mean", "count"])
print("\nExam_Score summary by Teacher_Quality:")
print(grouped_summary)



scores = df["Exam_Score"].to_numpy()

# Core statistics and index of maximum value
mean_score = scores.mean()

# ddof=0 by default (population std)
std_score_numpy = scores.std()         

# ddof=1 by default (sample std)
std_score_pandas = df["Exam_Score"].std()  
max_score = scores.max()
max_idx = scores.argmax()

print(f"\nNumPy Exam_Score -> mean: {mean_score:.2f}, std (ddof=0): {std_score_numpy:.2f}, max: {max_score} at index {max_idx}")
print(f"Pandas Exam_Score std (ddof=1): {std_score_pandas:.2f}")

# Boolean mask / threshold labeling with np.where
performance_tier = np.where(scores >= 80, "High", np.where(scores >= 65, "Medium", "Low"))
df["Performance_Tier"] = performance_tier
print("\nPerformance_Tier counts:")
print(df["Performance_Tier"].value_counts())

# Broadcasting normalization (z-score)
normalized_scores = (scores - mean_score) / std_score_numpy
print(f"\nNormalized scores preview (first 5): {np.round(normalized_scores[:5], 3)}")
