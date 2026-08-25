# 📊 Analisis Data & Visualisasi Infografis CDW 2026: "Risiko Berlapis"

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Competition: CDW 2026](https://img.shields.io/badge/Competition-CDW%202026-orange.svg)](context.md)

> Repositori ini berisi **pipeline pengolahan data end-to-end**, **pengujian statistik inferensial lengkap** (*Chi-Square, Cramér's V, ANOVA, Kruskal-Wallis, Multivariable Logistic Regression*), serta **11 aset visualisasi infografis berkualitas tinggi (300 DPI / Publication-Ready)** untuk Lomba Infografis CDW 2026.

---

## 🎯 1. Angle & Narasi Utama: "Risiko Berlapis"

> **"Siapa yang Paling Rentan Putus Kuliah di Perguruan Tinggi?"**

Mayoritas diskursus umum menganggap kegagalan studi (*Dropout / DO*) sebagai kegagalan personal mahasiswa. Namun analisis terhadap **5.000 mahasiswa lintas 15 fakultas dan 38 provinsi** membuktikan secara empiris bahwa putus kuliah merupakan **akumulasi kesenjangan struktural (*compounding risk*)**.

```
  0 FAKTOR RISIKO            1 FAKTOR RISIKO            2 FAKTOR RISIKO            3 FAKTOR RISIKO
┌──────────────────┐       ┌──────────────────┐       ┌──────────────────┐       ┌──────────────────┐
│ DO Rate: 1.1%    │ ───>  │ DO Rate: 3.6%    │ ───>  │ DO Rate: 9.1%    │ ───>  │ DO Rate: 14.3%   │
│ Rata2 IPK: 3.37  │       │ Rata2 IPK: 3.15  │       │ Rata2 IPK: 2.99  │       │ Rata2 IPK: 2.81  │
└──────────────────┘       └──────────────────┘       └──────────────────┘       └──────────────────┘
  [Aman: 2.344 mhs]          [Rendah: 1.426 mhs]        [Moderat: 853 mhs]         [Kritis: 377 mhs]
                                                                                   LONJAKAN 13× LIPAT!
```

---

## 🔑 2. Temuan Kunci & Pembuktian Statistik

| No | Temuan Kunci | Angka Bukti Empiris | Nilai Statistik & Signifikansi |
|---|---|---|---|
| 1 | **Efek Risiko Berlapis** | 3 Faktor Risiko $\rightarrow$ DO rate **14.3%** vs 0 Risiko **1.1%** | $\chi^2 = 238.4, p = 2.01 \times 10^{-44}$ (ANOVA $p = 1.12 \times 10^{-186}$) |
| 2 | **Early Warning IP Sem 1** | IP Sem 1 $< 2.50 \rightarrow$ DO **16.6%** vs $\ge 2.50 \rightarrow$ DO **0.9%** (Lonjakan **18.4×**) | 82.8% dari seluruh kasus DO kampus tertangkap di ambang ini |
| 3 | **Kesenjangan Tarif UKT** | Kelompok UKT 1 (**11.6% DO**) vs Kelompok UKT 8 (**0.5% DO**) (Celah **24×**) | $\chi^2 = 112.22, p = 3.18 \times 10^{-21}$, Cramér's V = 0.1498 |
| 4 | **Generasi Pertama Kuliah** | First-Gen DO **8.1%** vs Non-First-Gen **1.8%** (Celah **4.5×**) | Adjusted $\text{OR} = 2.12$ (95% CI: 1.49–3.03, $p < 0.001$) |
| 5 | **Bekerja Sambil Kuliah** | Mahasiswa Kerja DO **9.2%** vs Tidak Bekerja **2.5%** (Celah **3.7×**) | Adjusted $\text{OR} = 2.17$ (95% CI: 1.61–2.92, $p < 0.001$) |
| 6 | **Dukungan Keluarga** | Skala 1★ (**11.6% DO**) vs Skala 5★ (**1.8% DO**) (Proteksi **6.4×**) | Adjusted $\text{OR} = 0.81$ per +1 poin dukungan ($p = 0.003$) |
| 7 | **Rekam Jejak Prestasi** | Punya Prestasi (**1.2% DO**) vs Tanpa Prestasi (**7.9% DO**) | Adjusted $\text{OR} = 0.21$ (Mereduksi risiko DO sebesar **79.4%**) |
| 8 | **Paradoks Beasiswa** | Penerima Beasiswa Ekonomi Rendah (**9.0% DO**) vs Non-Penerima (**9.2% DO**) | $\chi^2 = 0.86, p = 0.353$ (**Bantuan tunai saja belum cukup**) |
| 9 | **Jenis Kelamin (Gender)** | Laki-laki (**4.2% DO**) vs Perempuan (**4.2% DO**) | $\chi^2 = 0.000094, p = 0.992$ (**Gender Netral**) |

---

## 🖼 3. Galeri Visualisasi Infografis

Semua visualisasi tersimpan di folder [`outputs/figures/`](outputs/figures/) dengan resolusi tinggi (300 DPI):

| Visualisasi | File | Deskripsi & Kegunaan |
|---|---|---|
| **Infografis Utama** | [`viz_01_infografis_utama.png`](outputs/figures/viz_01_infografis_utama.png) | Poster utama infografis dengan headline staircase 13×, stat cards, gap finansial, dan audit program. |
| **Trajektori IPK** | [`viz_02_trajektori_ipk.png`](outputs/figures/viz_02_trajektori_ipk.png) | Grafik garis longitudinal IPK Semester 1-10 yang menunjukkan celah struktural sejak semester awal. |
| **Matriks Risiko** | [`viz_03_matriks_risiko_heatmap.png`](outputs/figures/viz_03_matriks_risiko_heatmap.png) | Heatmap interaktif Status Ekonomi × First-Gen dan bar komposisi populasi. |
| **Peta Sebaran** | [`viz_04_peta_provinsi_fakultas.png`](outputs/figures/viz_04_peta_provinsi_fakultas.png) | Horizontal bar 12 provinsi DO tertinggi (luar Jawa) dan lollipop chart 15 fakultas. |
| **Scatter IPK** | [`viz_05_scatter_ipk_masastudi.png`](outputs/figures/viz_05_scatter_ipk_masastudi.png) | Titik sebaran 5.000 mahasiswa dengan highlight titik kritis mahasiswa DO vs masa studi. |
| **Distribusi Status** | [`viz_06_status_distribusi_kelompok.png`](outputs/figures/viz_06_status_distribusi_kelompok.png) | 100% Stacked bar chart status kelulusan per segmen interseksional. |
| **Kesenjangan Akses** | [`viz_07_kesenjangan_kesempatan.png`](outputs/figures/viz_07_kesenjangan_kesempatan.png) | Donut chart kepemilikan prestasi (68% vs 42%) dan bar kendala finansial (50% vs 22%). |
| **Dashboard Eksekutif** | [`viz_08_dashboard_komprehensif.png`](outputs/figures/viz_08_dashboard_komprehensif.png) | Dashboard 8-panel ringkas untuk pengambil kebijakan kampus. |
| **Early Warning** | [`viz_09_early_warning_semester1.png`](outputs/figures/viz_09_early_warning_semester1.png) | Visualisasi lonjakan risiko 18.4× lipat pada IP Semester 1 $< 2.50$. |
| **Gradien UKT & Ortu** | [`viz_10_gradient_ukt_pendidikan_ortu.png`](outputs/figures/viz_10_gradient_ukt_pendidikan_ortu.png) | Gradien UKT 1-8 dan kurva protektif pendidikan ayah. |
| **Forest Plot OR** | [`viz_11_odds_ratio_forest_plot.png`](outputs/figures/viz_11_odds_ratio_forest_plot.png) | Forest plot hasil regresi logistik multivariat beserta 95% Confidence Interval. |

---

## 📁 4. Struktur Repositori

```
CDW/
├── 1_profil_mahasiswa_umum.csv         # Tabel 1: Data demografis & akademik umum (5.000 baris)
├── 2_prestasi_mahasiswa.csv             # Tabel 2: Rekam jejak prestasi & kejuaraan (6.414 baris)
├── 3_generasi_pertama_kuliah.csv       # Tabel 3: Profil generasi pertama & keluarga (5.000 baris)
├── 4_status_sosial_ekonomi.csv         # Tabel 4: Kondisi ekonomi, UKT, & beasiswa (5.000 baris)
├── 5_riwayat_ipk_semester.csv          # Tabel 5: Riwayat nilai semester 1-10 (25.099 baris)
├── context.md                          # Dokumen panduan dan konteks lomba CDW 2026
├── requirements.txt                    # Dependensi paket Python
├── run_analysis.py                     # Entrypoint pipeline utama (sekali jalan)
├── src/                                # Modul source code Python
│   ├── __init__.py
│   ├── data_loader.py                  # Pemuatan, validasi, dan feature engineering
│   ├── statistical_analysis.py         # Chi-Square, ANOVA, Logistic Regression, Early Warning
│   ├── visualizer.py                   # Pembuat 11 visualisasi grafis 300 DPI
│   └── insight_generator.py            # Eksportir tabel dan generator laporan markdown
└── outputs/                            # Hasil keluaran pipeline
    ├── figures/                        # 11 file PNG resolusi tinggi (300 DPI)
    ├── tables/                         # 9 file CSV tabel statistik dan agregasi
    └── reports/                        # Dokumen laporan lengkap & storyboard infografis
        ├── LAPORAN_ANALISIS_LENGKAP.md
        └── STORYBOARD_INFOGRAFIS.md
```

---

## 🚀 5. Cara Menjalankan Pipeline

### 1. Prasyarat Lingkungan
Pastikan Anda menggunakan Python 3.10 atau versi yang lebih baru:
```bash
python3 --version
```

### 2. Instalasi Dependensi
```bash
# Buat virtual environment (opsional)
python3 -m venv .venv
source .venv/bin/activate  # Untuk Linux/macOS
# .venv\Scripts\activate   # Untuk Windows

# Install paket yang dibutuhkan
pip install -r requirements.txt
```

### 3. Eksekusi Pipeline Otomatis
Jalankan satu perintah berikut untuk memproses seluruh data, menjalankan uji statistik, dan menghasilkan semua visualisasi serta laporan:
```bash
python run_analysis.py
```

---

## 💡 6. Rekomendasi Kebijakan (Call-to-Action)

1. **Early Warning System di Semester 1:**  
   Ambang batas $\text{IP} < 2.50$ di semester pertama harus menjadi *trigger* otomatis pendampingan akademik intensif sebelum mahasiswa memasuki semester 2.
2. **Beasiswa Holistik (Non-Finansial):**  
   Bantuan finansial harus diintegrasikan dengan bimbingan karier, pembebasan jam kerja berlebih, dan dukungan psikososial.
3. **Keterlibatan Keluarga (Family Engagement):**  
   Membangun jembatan komunikasi kampus dengan orang tua mahasiswa generasi pertama untuk memaksimalkan faktor protektif keluarga.

---

**Lisensi:** MIT License © 2026 Tim CDW RelV-Dev
