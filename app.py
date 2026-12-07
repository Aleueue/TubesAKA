import streamlit as st
import pandas as pd
from algos import random_matrix, ukur_waktu, iterative, strassen
from peringkat import muat_kekuatan, bangun_matriks, hitung_peringkat

st.title("Perkalian Matriks: Iteratif vs Strassen")

ALGO = {
    "Iteratif (standar)": iterative,
    "Rekursif (Strassen)": strassen,
}

nama_klub, skor_klub = muat_kekuatan()

st.header("1. Tim yang ikut")
st.write(f"Ada {len(nama_klub)} klub dengan rata-rata Overall 11 pemain terbaik tertinggi di FIFA22.")
st.dataframe(pd.DataFrame({"No": range(1, len(nama_klub) + 1), "Klub": nama_klub}).set_index("No"))

st.header("2. Kekuatan tim")
st.caption("Kekuatan = rata-rata Overall 11 pemain terbaik tiap klub (dari kolom Overall di CSV).")
tabel_kuat = pd.DataFrame({"Klub": nama_klub, "Kekuatan": skor_klub}).set_index("Klub")
st.dataframe(tabel_kuat)
st.bar_chart(tabel_kuat)

st.header("3. Simulasi pertandingan")
st.caption("Matriks ini SINTETIS, dihitung dari selisih kekuatan. Bukan hasil pertandingan asli.")
st.write("Baris i, kolom j = peluang klub di baris i menang atas klub di kolom j. Diagonal 0 karena klub tidak melawan dirinya sendiri.")
st.latex(r"M_{ij} = \frac{1}{1 + e^{-(s_i - s_j)/2}}, \quad M_{ii} = 0")
st.markdown(
    "- $s_i$ = kekuatan klub ke-$i$ (rata-rata Overall 11 pemain terbaik)\n"
    "- Selisih $s_i - s_j$ besar → peluang mendekati 1\n"
)

M = bangun_matriks(skor_klub)
st.dataframe(pd.DataFrame(M, index=nama_klub, columns=nama_klub).round(3))

st.header("4. Peringkat")
pilih_peringkat = st.radio("Algoritma untuk M × M", list(ALGO), horizontal=True)
tabel_peringkat = hitung_peringkat(nama_klub, M, ALGO[pilih_peringkat])
st.dataframe(tabel_peringkat)

st.subheader("Waktu perkalian M × M (n = 16)")
waktu = []
for nm, fn in ALGO.items():
    terbaik = min(ukur_waktu(fn, M, M) for _ in range(5))
    waktu.append({"Algoritma": nm, "Waktu (detik)": terbaik})
tabel_waktu = pd.DataFrame(waktu).set_index("Algoritma")
st.dataframe(tabel_waktu)
st.bar_chart(tabel_waktu)
st.caption("Waktu = yang tercepat dari 5 kali percobaan.")

st.subheader("Pengujian beberapa ukuran n")
ukuran_uji = st.multiselect(
    "Ukuran n untuk grafik", [2, 4, 8, 16, 32, 64, 128], default=[2, 4, 8, 16, 32, 64]
)

if st.button("Jalankan pengujian"):
    data_uji = []
    for m in sorted(ukuran_uji):
        A = random_matrix(m)
        B = random_matrix(m)
        for nm, fn in ALGO.items():
            t = min(ukur_waktu(fn, A, B) for _ in range(3))
            data_uji.append({"n": m, "Algoritma": nm, "Waktu (detik)": t})
    if data_uji:
        tabel_uji = pd.DataFrame(data_uji).pivot(index="n", columns="Algoritma", values="Waktu (detik)")
        st.dataframe(tabel_uji)
        st.line_chart(tabel_uji)
        st.caption("Waktu = yang tercepat dari 3 kali percobaan. Garis Strassen bisa lebih tinggi karena overhead Python.")


st.header("5. Analisis kompleksitas")


st.markdown("**Iteratif (tiga loop)**")
st.latex(r"T(n) = \sum_{i=1}^{n}\sum_{j=1}^{n}\sum_{k=1}^{n} 1 = n^{3} \;\Rightarrow\; \Theta(n^{3})")


st.markdown("**Strassen (relasi rekurensi)**")
st.markdown("Operasi dasar: perkalian. Ada 7 panggilan rekursif pada ukuran n/2.")
st.latex(r"T(n)=\begin{cases}1, & n=1\\ 7\,T\!\left(\dfrac{n}{2}\right), & n>1\end{cases} \;\Rightarrow\; T(n) = \Theta(n^{\log_2 7}) \approx \Theta(n^{2{,}81})")


n_klub = len(nama_klub)
k = n_klub.bit_length() - 1
st.markdown(f"**Pada matriks peringkat ini (n = {n_klub}):**")
st.write(f"- Iteratif: {n_klub}³ = {n_klub**3} perkalian.")
st.write(f"- Strassen: 7^{k} = {7**k} perkalian dasar, karena rekursinya turun {k} tingkat sampai ukuran 1×1.")
st.caption("Isi matriks (peluang antar klub) tidak memengaruhi jumlah operasi. Hanya ukuran n yang menentukan.")

st.header("Kesimpulan")
st.write(
    "Dari hasil percobaan, untuk matriks berukuran kecil seperti n = 16, "
    "metode iteratif lebih cepat daripada Strassen. Strassen memang "
    "mengurangi jumlah perkalian (2401 dibanding 4096), tapi ia butuh jauh "
    "lebih banyak penjumlahan dan harus berkali-kali membagi serta "
    "menggabungkan matriks, sehingga waktunya malah lebih lama."
)
st.write(
    "Meski begitu, kalau dilihat dari kompleksitasnya, Strassen "
    "Θ(n^2,81) tumbuh lebih lambat daripada iteratif Θ(n^3). Jadi kalau "
    "ukuran matriksnya terus diperbesar, pada suatu titik Strassen akan "
    "menyusul dan menjadi lebih cepat."
)