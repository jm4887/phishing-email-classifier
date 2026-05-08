import pandas as pd

df1 = pd.read_csv("data/new_clean_email.csv")
df2 = pd.read_csv("data/cleanformodels.csv")

print("DF1:")
print(df1.head())
print(df1.columns)

print("\nDF2:")
print(df2.head())
print(df2.columns)