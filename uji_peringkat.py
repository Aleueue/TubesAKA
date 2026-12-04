from peringkat import *
from algos import strassen

nama, skor = muat_kekuatan()
M = bangun_matriks(skor)
print(hitung_peringkat(nama, M, strassen).head(3))