import math
import pandas as pd
from algos import iterative, strassen

def muat_kekuatan(path="FIFA22_official_data.csv", n_klub=16):
    df = pd.read_csv(path).dropna(subset=["Club", "Overall"])
    df["Club"] = df["Club"].astype(str).str.strip()
    df = df[~df["Club"].str.fullmatch(r"\d+")]
    klub = df.groupby("Club").apply(
        lambda g: g.nlargest(11, "Overall")["Overall"].mean()
    ).sort_values(ascending=False)
    top = klub.head(n_klub)
    return top.index.tolist(), top.tolist()

def bangun_matriks(skor):
    N = len(skor)
    p = lambda a, b: 1 / (1 + math.exp(-(a - b) / 2))
    return [[0.0 if i == j else p(skor[i], skor[j]) for j in range(N)] for i in range(N)]

def hitung_peringkat(nama, M, algo):
    M2 = algo(M, M)
    total = [sum(M[i]) + sum(M2[i]) for i in range(len(M))]
    df = pd.DataFrame({"Klub": nama, "Skor": total})
    df = df.sort_values("Skor", ascending=False).reset_index(drop=True)
    df.index += 1
    return df