import pandas as pd

df = pd.read_csv("FIFA22_official_data.csv")
df = df.dropna(subset=["Club", "Overall"])
df["Club"] = df["Club"].astype(str).str.strip()
df = df[~df["Club"].str.fullmatch(r"\d+")]

def kuat(g):
    return g.nlargest(11, "Overall")["Overall"].mean()

klub = df.groupby("Club").apply(kuat).sort_values(ascending=False)
print("111648" in klub.index)
print(klub.head(16).index.tolist())