import math
import pandas as pd
from algos import iterative, strassen


df = pd.read_csv("FIFA22_official_data.csv")
df = df.dropna(subset=["Club", "Overall"])
df["Club"] = df["Club"].astype(str).str.strip()
df = df[~df["Club"].str.fullmatch(r"\d+")]

def kuat(g):
    return g.nlargest(11, "Overall")["Overall"].mean()

klub = df.groupby("Club").apply(kuat).sort_values(ascending=False)
top = klub.head(16)
nama = top.index.tolist()
skor = top.tolist()

def peluang(a, b):
    return 1 / (1 + math.exp(-(a - b) / 2))

N = len(nama)
M = [[0.0 if i == j else peluang(skor[i], skor[j]) for j in range(N)] for i in range(N)]

M2_it = iterative(M, M)
M2_st = strassen(M, M)

selisih = max(abs(M2_it[i][j] - M2_st[i][j]) for i in range(N) for j in range(N))
print("Selisih maks:", selisih)

total = [sum(M[i]) + sum(M2_st[i]) for i in range(N)]
hasil = sorted(zip(nama, total), key=lambda x: -x[1])
for r, (n_, t) in enumerate(hasil, 1):
    print(r, n_, round(t, 3))