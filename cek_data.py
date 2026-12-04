import pandas as pd

df = pd.read_csv("FIFA22_official_data.csv")
print(df.shape)
print(df[["Name", "Club", "Overall", "Nationality"]].head())
print(df["Club"].nunique())
