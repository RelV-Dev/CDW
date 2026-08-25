# 📑 Laporan Analisis Data Komprehensif: Kesenjangan Struktural & Ketahanan Studi Mahasiswa (CDW 2026)

**Penulis:** Tim Analisis Data CDW 2026  
**Cakupan Data:** 5.000 Mahasiswa · 15 Fakultas · 44 Program Studi · 38 Provinsi · Angkatan 2019–2025  
**Integritas Relasi:** 100% Validated (T1, T3, T4 Relasi 1:1; T2 Prestasi 6.414 Baris; T5 Riwayat 25.099 Nilai Semester)

---

## 🎯 1. Executive Summary & Temuan Kunci

Berdasarkan eksplorasi data mendalam dan pengujian statistik inferensial (*Chi-Square of Independence, Cramér's V, ANOVA, Kruskal-Wallis, Multivariable Logistic Regression*), ditemukan benang merah fundamental: **Risiko putus kuliah (Dropout/DO) di perguruan tinggi bukanlah fenomena acak akibat kegagalan individu semata, melainkan akumulasi beban struktural berlapis (*compounding risk*)**.

### Angka Headline Kunci:
1. **Efek Risiko Berlapis (13× Lipat):** Mahasiswa yang memikul 3 beban risiko sekaligus (Generasi Pertama + Ekonomi Rendah + Bekerja Sambil Kuliah) memiliki tingkat DO **14.3%**, melonjak **13 kali lipat** dibandingkan mahasiswa tanpa beban risiko (**1.1%**). Uji Chi-Square ($p = 2.01 \times 10^{-44}$) dan ANOVA ($p = 1.12 \times 10^{-186}$) membuktikan signifikansi absolut.
2. **Early Warning Critical Spike (18.4× Lipat):** Mahasiswa yang memperoleh IP Semester 1 $< 2.50$ memiliki angka DO **16.6%** vs **0.9%** pada mereka yang ber-IP $\ge 2.50$. Sebanyak **82.8% dari seluruh kasus DO kampus** berasal dari mahasiswa dengan IP Semester 1 $< 2.50$.
3. **Celah Kesenjangan UKT (24× Lipat):** Mahasiswa pada Kelompok UKT 1 mencatat DO rate **11.6%**, berbanding terbalik dengan Kelompok UKT 8 yang hanya **0.5%**.
4. **Gradien Transmisi Pendidikan Orang Tua:** Tingkat DO menurun secara monotonik sempurna seiring naiknya pendidikan orang tua (Ayah Tidak Sekolah = **16.7% DO**, SD = **8.1%**, SMA = **5.3%**, S1 = **1.5%**, S3 = **0.0%**).
5. **Dukungan Keluarga sebagai Benteng Protektif Terkuat (6.4× Lipat):** Mahasiswa dengan skala dukungan keluarga tertinggi (5★) memiliki DO rate hanya **1.8%**, berbanding **11.6%** pada dukungan terendah (1★).
6. **Paradoks Intervensi (Bantuan Finansial Saja Tidak Cukup):** Beasiswa pada kelompok ekonomi rendah mencatat DO rate **9.0%** (penerima) vs **9.2%** (bukan penerima) — bantuan finansial murni tanpa bimbingan holistik belum mampu menekan laju dropout.

---

## 📊 2. Hasil Uji Statistik Inferensial

### A. Uji Independensi Chi-Square & Ukuran Efek (Cramér's V) Terhadap Dropout (`is_DO`)

| Peringkat | Variabel Prediktor | Nilai $\chi^2$ | $p$-value | Cramér's V | Interpretasi |
|---|---|---|---|---|---|
| 1 | Rekam Jejak Prestasi | 155.18 | $1.28 \times 10^{-35}$ | 0.1762 | Sangat Signifikan (Protektif Kuat) |
| 2 | Status Generasi Pertama (First-Gen) | 115.75 | $5.40 \times 10^{-27}$ | 0.1521 | Sangat Signifikan (Faktor Risiko) |
| 3 | Kelompok Tarif UKT (1-8) | 112.22 | $3.18 \times 10^{-21}$ | 0.1498 | Sangat Signifikan (Gradien Ekonomi) |
| 4 | Pendidikan Terakhir Ayah | 104.22 | $1.45 \times 10^{-19}$ | 0.1444 | Sangat Signifikan |
| 5 | Bekerja Sambil Kuliah | 100.84 | $9.97 \times 10^{-24}$ | 0.1420 | Sangat Signifikan (Beban Waktu) |
| 6 | Kategori Sosial Ekonomi | 98.16 | $4.85 \times 10^{-22}$ | 0.1401 | Sangat Signifikan |
| 7 | Kendala Utama yang Dihadapi | 96.09 | $1.08 \times 10^{-20}$ | 0.1386 | Sangat Signifikan |
| 8 | Skala Dukungan Keluarga (1-5) | 93.26 | $2.68 \times 10^{-19}$ | 0.1366 | Sangat Signifikan (Protektif) |
| 9 | Status Kepemilikan Rumah | 52.50 | $3.98 \times 10^{-12}$ | 0.1025 | Sangat Signifikan |
| 10 | Jenis Kelamin (Gender) | 0.00 | 0.9923 | 0.0001 | **Tidak Signifikan (Gender Netral)** |

### B. Model Regresi Logistik Multivariat (Adjusted Odds Ratios)

Model regresi logistik multivariat digunakan untuk mengontrol seluruh kovariat secara simultan:

$$\text{Logit}(P(\text{DO})) = \beta_0 + \beta_1(\text{FirstGen}) + \beta_2(\text{Ekonomi}) + \beta_3(\text{Kerja}) + \beta_4(\text{Dukungan}) + \beta_5(\text{Prestasi}) + \beta_6(\text{LuarJawa})$$

* **Generasi Pertama Kuliah:** $\text{OR} = 2.12$ (95% CI: 1.49 – 3.03, $p < 0.001$) → Mahasiswa first-gen memiliki risiko DO **2.12× lebih besar** secara independen.
* **Bekerja Sambil Kuliah:** $\text{OR} = 2.17$ (95% CI: 1.61 – 2.92, $p < 0.001$) → Bekerja part-time/full-time melipatgandakan risiko DO hingga **2.17×**.
* **Memiliki Rekam Prestasi:** $\text{OR} = 0.21$ (95% CI: 0.14 – 0.30, $p < 0.001$) → Prestasi menurunkan kemungkinan DO sebesar **79.4%**.
* **Tingkat Dukungan Keluarga:** $\text{OR} = 0.81$ per kenaikan 1 poin (95% CI: 0.70 – 0.93, $p = 0.003$) → Setiap kenaikan skala dukungan keluarga mereduksi risiko DO sebesar **19.3%**.

---

## 🔬 3. Detail Analisis & Temuan Spesifik

### A. Anatomi Efek Berlapis (Compounding Risk)
| Skor Risiko | Kriteria | Jumlah Mahasiswa | Rata-rata IPK | DO Rate | Lulus Rate |
|---|---|---|---|---|---|
| **0** | Tidak First-Gen, Ekonomi Menengah/Tinggi, Tidak Kerja | 2.344 (46.9%) | 3.37 | **1.1%** | 23.2% |
| **1** | Memiliki 1 dari 3 faktor risiko | 1.426 (28.5%) | 3.15 | **3.6%** | 19.8% |
| **2** | Memiliki 2 dari 3 faktor risiko | 853 (17.1%) | 2.99 | **9.1%** | 15.8% |
| **3** | Memiliki ketiga faktor risiko sekaligus | 377 (7.5%) | 2.81 | **14.3%** | 11.9% |

### B. Analisis Longitudinal IPK (Semester 1 s.d. 10)
Pelacakan 25.099 catatan semester menunjukkan bahwa mahasiswa berisiko tinggi (skor 3) sudah mengawali perkuliahan dengan defisit IPK sejak Semester 1 (rata-rata 2.76 vs 3.34 pada skor 0) dan mengalami stagnasi di kisaran $\le 2.85$ hingga semester akhir, tanpa pernah mampu mengejar kelompok 0-risiko.

### C. Analisis Kesenjangan Kesempatan (Opportunity Gap)
* **Partisipasi Prestasi:** Mahasiswa Non-First-Gen memiliki peluang **67.5%** mencatatkan prestasi lomba/kompetisi, sedangkan mahasiswa First-Gen hanya **42.0%** (Gap 1.6×).
* **Beban Finansial:** Sebanyak **50.2%** mahasiswa First-Gen menyatakan kendala finansial sebagai rintangan terbesar, berbanding hanya **22.2%** pada mahasiswa Non-First-Gen (Gap 2.3×).

---

## 💡 4. Rekomendasi Kebijakan Kampus (Call-to-Action)

1. **Early Warning & Early Intervention di Semester 1:**  
   Pihak program studi harus memasang sistem deteksi otomatis ketika IP Semester 1 $< 2.50$, dengan intervensi remedial dan konseling akademik langsung sebelum mahasiswa masuk semester 2.
2. **Beasiswa Terintegrasi Non-Finansial (Holistic Scholarship):**  
   Bantuan biaya kuliah harus dipaketkan dengan *mentoring peer-to-peer*, akses magang berbayar di dalam kampus, serta pembebasan jam kerja berlebih bagi mahasiswa pekerja.
3. **Program Keterlibatan Keluarga (Family Engagement):**  
   Mengingat dukungan keluarga adalah faktor protektif terkuat, kampus perlu menyelenggarakan sosialisasi khusus bagi orang tua mahasiswa generasi pertama untuk membangun pemahaman mengenai tuntutan studi.
