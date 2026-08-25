"""
data_loader.py
==============
Modul untuk memuat, memvalidasi, menggabungkan, dan merekayasa fitur (feature engineering)
dari ke-5 tabel dataset mahasiswa CDW 2026.
"""

import os
import pandas as pd
import numpy as np


def get_region(provinsi: str) -> str:
    """Mengelompokkan provinsi ke dalam kepulauan / region besar di Indonesia."""
    sumatra = [
        'Aceh', 'Sumatera Utara', 'Sumatera Barat', 'Riau', 'Kepulauan Riau',
        'Jambi', 'Sumatera Selatan', 'Kepulauan Bangka Belitung', 'Bengkulu', 'Lampung'
    ]
    jawa = [
        'DKI Jakarta', 'Jawa Barat', 'Jawa Tengah', 'DI Yogyakarta', 'Jawa Timur', 'Banten'
    ]
    bali_nusa = ['Bali', 'Nusa Tenggara Barat', 'Nusa Tenggara Timur']
    kalimantan = [
        'Kalimantan Barat', 'Kalimantan Tengah', 'Kalimantan Selatan', 'Kalimantan Timur', 'Kalimantan Utara'
    ]
    sulawesi = [
        'Sulawesi Utara', 'Sulawesi Tengah', 'Sulawesi Selatan', 'Sulawesi Tenggara', 'Gorontalo', 'Sulawesi Barat'
    ]
    maluku_papua = [
        'Maluku', 'Maluku Utara', 'Papua', 'Papua Barat', 'Papua Selatan', 'Papua Tengah', 'Papua Pegunungan', 'Papua Barat Daya'
    ]

    if provinsi in jawa:
        return 'Jawa'
    elif provinsi in sumatra:
        return 'Sumatra'
    elif provinsi in sulawesi:
        return 'Sulawesi'
    elif provinsi in kalimantan:
        return 'Kalimantan'
    elif provinsi in bali_nusa:
        return 'Bali-Nusa Tenggara'
    elif provinsi in maluku_papua:
        return 'Maluku-Papua'
    return 'Lainnya'


def load_raw_data(data_dir: str = '.'):
    """
    Memuat ke-5 file CSV raw dataset CDW 2026.
    
    Parameters
    ----------
    data_dir : str
        Direktori tempat file CSV berada.
        
    Returns
    -------
    tuple of pd.DataFrame
        (df1, df2, df3, df4, df5)
    """
    path1 = os.path.join(data_dir, '1_profil_mahasiswa_umum.csv')
    path2 = os.path.join(data_dir, '2_prestasi_mahasiswa.csv')
    path3 = os.path.join(data_dir, '3_generasi_pertama_kuliah.csv')
    path4 = os.path.join(data_dir, '4_status_sosial_ekonomi.csv')
    path5 = os.path.join(data_dir, '5_riwayat_ipk_semester.csv')

    df1 = pd.read_csv(path1, sep=';', encoding='utf-8-sig')
    df2 = pd.read_csv(path2, sep=';', encoding='utf-8-sig')
    df3 = pd.read_csv(path3, sep=';', encoding='utf-8-sig')
    df4 = pd.read_csv(path4, sep=';', encoding='utf-8-sig')
    df5 = pd.read_csv(path5, sep=';', encoding='utf-8-sig')

    return df1, df2, df3, df4, df5


def aggregate_prestasi(df2: pd.DataFrame) -> pd.DataFrame:
    """Mengagregasi rekam jejak prestasi mahasiswa per ID."""
    summary = df2.groupby('ID_Mahasiswa').agg(
        total_prestasi=('Capaian_Prestasi', 'count'),
        total_juara=('Capaian_Prestasi', lambda x: (x.str.startswith('Juara')).sum()),
        total_nasional_intl=('Tingkat_Kegiatan', lambda x: x.isin(['Tingkat Nasional', 'Tingkat Internasional']).sum()),
        prestasi_akademik=('Jenis_Prestasi', lambda x: (x == 'Akademik').sum()),
        prestasi_non_akademik=('Jenis_Prestasi', lambda x: (x == 'Non-Akademik').sum())
    ).reset_index()
    return summary


def aggregate_riwayat_ipk(df5: pd.DataFrame) -> pd.DataFrame:
    """Mengagregasi dinamika IP semester dan mendeteksi early warning signals."""
    df5_sorted = df5.sort_values(by=['ID_Mahasiswa', 'Semester_Ke']).copy()
    df5_sorted['prev_IP'] = df5_sorted.groupby('ID_Mahasiswa')['IP_Semester'].shift(1)
    df5_sorted['delta_IP'] = df5_sorted['IP_Semester'] - df5_sorted['prev_IP']
    df5_sorted['severe_drop'] = (df5_sorted['delta_IP'] <= -0.5).astype(int)

    summary = df5_sorted.groupby('ID_Mahasiswa').agg(
        total_semester_tercatat=('Semester_Ke', 'count'),
        ip_semester_1=('IP_Semester', 'first'),
        ip_semester_terakhir=('IP_Semester', 'last'),
        ipk_kumulatif_terakhir=('IPK_Kumulatif', 'last'),
        ip_min=('IP_Semester', 'min'),
        ip_max=('IP_Semester', 'max'),
        ip_std=('IP_Semester', 'std'),
        max_ip_drop=('delta_IP', 'min'),
        pernah_severe_drop=('severe_drop', 'max')
    ).reset_index()
    summary['ip_std'] = summary['ip_std'].fillna(0)
    summary['max_ip_drop'] = summary['max_ip_drop'].fillna(0)
    return summary


def prepare_master_dataset(data_dir: str = '.') -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Memuat dan menggabungkan seluruh tabel menjadi Master DataFrame dengan Feature Engineering lengkap.
    
    Returns
    -------
    tuple of (df_master, df2_raw, df5_raw)
    """
    df1, df2, df3, df4, df5 = load_raw_data(data_dir)

    # 1. Merge Tabel 1, 3, 4 (Relasi 1:1 sempurna)
    df_merged = df1.merge(df3, on='ID_Mahasiswa', suffixes=('', '_df3'))
    df_merged = df_merged.merge(df4, on='ID_Mahasiswa', suffixes=('', '_df4'))

    # 2. Merge Agregat Prestasi (Tabel 2)
    prestasi_agg = aggregate_prestasi(df2)
    df_merged = df_merged.merge(prestasi_agg, on='ID_Mahasiswa', how='left')
    df_merged['total_prestasi'] = df_merged['total_prestasi'].fillna(0).astype(int)
    df_merged['total_juara'] = df_merged['total_juara'].fillna(0).astype(int)
    df_merged['total_nasional_intl'] = df_merged['total_nasional_intl'].fillna(0).astype(int)
    df_merged['prestasi_akademik'] = df_merged['prestasi_akademik'].fillna(0).astype(int)
    df_merged['prestasi_non_akademik'] = df_merged['prestasi_non_akademik'].fillna(0).astype(int)
    df_merged['has_prestasi'] = (df_merged['total_prestasi'] > 0).astype(int)

    # 3. Merge Agregat Riwayat IPK (Tabel 5)
    ipk_agg = aggregate_riwayat_ipk(df5)
    df_merged = df_merged.merge(ipk_agg, on='ID_Mahasiswa', how='left')

    # 4. Feature Engineering
    # Status Mahasiswa Flags
    df_merged['is_DO'] = (df_merged['Status_Mahasiswa'] == 'Non-Aktif/DO').astype(int)
    df_merged['is_Lulus'] = (df_merged['Status_Mahasiswa'] == 'Lulus').astype(int)
    df_merged['is_Cuti'] = (df_merged['Status_Mahasiswa'] == 'Cuti').astype(int)
    df_merged['is_Aktif'] = (df_merged['Status_Mahasiswa'] == 'Aktif').astype(int)

    # 3 Faktor Risiko Utama
    df_merged['risk_first_gen'] = (df_merged['Status_Generasi_Pertama'] == 'Ya').astype(int)
    df_merged['risk_ekonomi'] = (df_merged['Kategori_Ekonomi'] == 'Rendah').astype(int)
    df_merged['risk_kerja'] = (df_merged['Bekerja_Sambil_Kuliah'] == 'Ya').astype(int)
    df_merged['risk_score'] = (
        df_merged['risk_first_gen'] +
        df_merged['risk_ekonomi'] +
        df_merged['risk_kerja']
    )
    df_merged['risk_category'] = df_merged['risk_score'].map({
        0: '0 Faktor (Aman)',
        1: '1 Faktor (Rendah)',
        2: '2 Faktor (Moderat)',
        3: '3 Faktor (Kritis)'
    })

    # Geografis
    df_merged['Region_Pulau'] = df_merged['Provinsi_Asal'].apply(get_region)
    df_merged['is_Jawa'] = (df_merged['Region_Pulau'] == 'Jawa').map({True: 'Jawa', False: 'Luar Jawa'})

    # Early Warning Signal Semester 1
    df_merged['first_sem_critical'] = (df_merged['ip_semester_1'] < 2.5).astype(int)
    df_merged['first_sem_tier'] = pd.cut(
        df_merged['ip_semester_1'],
        bins=[0, 2.5, 3.0, 3.5, 4.0],
        labels=['Kritis (<2.50)', 'Waspada (2.50-3.00)', 'Baik (3.00-3.50)', 'Sangat Baik (3.50-4.00)']
    )

    # UKT Tiers
    df_merged['ukt_tier'] = pd.cut(
        df_merged['Kategori_UKT'],
        bins=[0, 2, 5, 8],
        labels=['UKT Rendah (1-2)', 'UKT Menengah (3-5)', 'UKT Tinggi (6-8)']
    )

    # Skor Pendidikan Orang Tua (Ordinal)
    edu_map = {
        'Tidak Sekolah': 0,
        'SD': 1,
        'SMP': 2,
        'SMA/SMK': 3,
        'D3': 4,
        'S1': 5,
        'S2': 6,
        'S3': 7
    }
    df_merged['edu_score_ayah'] = df_merged['Pendidikan_Terakhir_Ayah'].map(edu_map).fillna(0).astype(int)
    df_merged['edu_score_ibu'] = df_merged['Pendidikan_Terakhir_Ibu'].map(edu_map).fillna(0).astype(int)
    df_merged['edu_score_max'] = df_merged[['edu_score_ayah', 'edu_score_ibu']].max(axis=1)

    # Beban Tanggungan Keluarga Tinggi
    df_merged['high_dependency'] = (df_merged['Jumlah_Tanggungan_Keluarga'] >= 4).astype(int)

    return df_merged, df2, df5


if __name__ == '__main__':
    df, df2, df5 = prepare_master_dataset('.')
    print(f"Data master berhasil dimuat: {df.shape[0]} baris, {df.shape[1]} kolom.")
    print("Distribusi Skor Risiko:")
    print(df['risk_score'].value_counts().sort_index())
