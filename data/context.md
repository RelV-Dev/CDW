Sudah saya baca guidebook-nya, cek kamus data-nya, dan saya explore langsung ke-5 file CSV-nya (5.000 mahasiswa, semua ID cocok sempurna antar tabel — datanya bersih, tidak ada nilai kosong). Berikut breakdown-nya.

## 1. Yang perlu diperhatikan soal timeline

Ini penting: **pendaftaran sudah ditutup 13 Agustus 2026**, dan hari ini 20 Agustus. *Rilis Dataset & Technical Meeting* penyisihan dijadwalkan **besok, 21 Agustus** — jadi kalau kamu/tim sudah terdaftar, dataset yang kamu upload ini kemungkinan besar dataset resminya (atau versi yang sama akan dikonfirmasi besok). Deadline submit infografis penyisihan: **25 September 2026**.

Satu detail teknis yang gampang kelewat: larangan "AI generatif untuk elemen visual utama" **hanya disebutkan eksplisit untuk babak final** (live sprint 28 Okt). Di babak penyisihan, tools disebut "bebas" tanpa larangan itu — jadi ada ruang lebih untuk pakai AI-assist di tahap ini, tapi tetap wajib insight & analisisnya hasil kerja tim sendiri.

## 2. Validasi struktur data

Kamus data-nya akurat — semua sesuai realita di file:
- **5.000 mahasiswa**, 15 fakultas, 44 prodi, 38 provinsi, angkatan 2019–2025
- Tabel 1/3/4 relasi 1:1 sempurna (5.000 baris masing-masing, ID identik)
- Tabel 2 (prestasi): 6.414 baris — satu-ke-banyak, tidak semua mahasiswa punya baris
- Tabel 5 (riwayat IPK): 25.099 baris semester

## 3. Insight yang saya temukan (ini bagian pentingnya)

Saya jalankan eksplorasi + uji statistik cepat. Ada satu benang merah kuat yang keluar dari data: **kesenjangan struktural dalam ketahanan studi (retention)**.

**Temuan individual yang signifikan:**
| Faktor | Kelompok rentan | Kelompok pembanding | Gap |
|---|---|---|---|
| Status generasi pertama | DO 8,1% | DO 1,8% | ~4,5x |
| Kategori ekonomi rendah | DO 9,1% | DO 1,1% (ekonomi tinggi) | ~8x |
| Bekerja sambil kuliah | DO 9,2%, lulus 12,5% | DO 2,5%, lulus 22,6% | — |
| Kendala utama (first-gen) | 50,2% finansial | 22,2% (non first-gen) | — |
| Prestasi/juara (first-gen) | 22,3% pernah juara | 43,3% (non first-gen) | ~2x |

**Yang paling kuat — efek berlapis (compounding):** saya gabungkan 3 faktor risiko (generasi pertama, ekonomi rendah, kerja sambil kuliah) jadi skor 0–3:

| Jumlah faktor risiko | n mahasiswa | Rata-rata IPK | DO rate | Lulus rate |
|---|---|---|---|---|
| 0 | 2.344 | 3,37 | 1,1% | 23,2% |
| 1 | 1.426 | 3,15 | 3,6% | 19,8% |
| 2 | 853 | 2,99 | 9,1% | 15,8% |
| 3 | 377 | 2,81 | 14,3% | 11,9% |

Polanya nyaris linear dan signifikan secara statistik (chi-square p≈2×10⁻⁴⁴, ANOVA p≈1×10⁻¹⁸⁶) — mahasiswa dengan ketiga faktor risiko sekaligus **13x lebih mungkin DO** dibanding yang tidak punya faktor risiko sama sekali.

**Temuan kontra-intuitif** (bagus untuk "kedalaman insight"): program pendampingan mahasiswa first-gen justru **tidak** menurunkan DO rate (8,5% ikut vs 7,5% tidak ikut) — kemungkinan karena bias seleksi (yang paling berisiko justru yang paling didorong ikut program), tapi ini layak diangkat sebagai catatan kritis, bukan disembunyikan. Beasiswa pada kelompok ekonomi rendah juga hampir tidak mengubah DO rate (9,0% vs 9,2%) — sinyal bahwa bantuan finansial saja belum cukup tanpa dukungan non-finansial. Sebaliknya, **tingkat dukungan keluarga** menunjukkan hubungan dosis-respons yang jelas: DO turun dari 12,9% (dukungan terendah) ke 3,1% (dukungan tertinggi).

Sebagai pembanding, gender ternyata **tidak** menunjukkan gap berarti (IPK & DO rate hampir identik) — jadi bukan angle yang menarik untuk cerita utama.

## 4. Rekomendasi arah infografis

Dengan bobot penilaian *Akurasi Data & Kedalaman Insight (25%)* dan *Storytelling (20%)* sebagai porsi terbesar, angle **"Risiko Berlapis: Siapa yang Paling Rentan Putus Kuliah?"** paling kuat karena:
- Punya angka headline yang tajam dan mudah diingat (13x lipat, 8x lipat)
- Naratifnya jelas: bukan satu faktor tunggal, tapi akumulasi
- Ada temuan kontra-intuitif (program bantuan belum efektif) yang menunjukkan kedalaman analisis, bukan cuma deskriptif
- Relevan untuk audiens pengambil kebijakan kampus — cocok dengan semangat "Empowering Indonesia through Data & AI"

Struktur visual yang bisa dipakai: funnel/staircase 0→3 faktor risiko sebagai sentral, didukung breakdown kendala utama dan efektivitas intervensi (pendampingan/beasiswa) sebagai twist.

Mau saya lanjutkan gali lebih dalam (misalnya per fakultas/provinsi, atau bikin draf storyboard section-by-section untuk infografisnya), atau langsung saya buatkan mockup layout-nya?
