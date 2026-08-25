#!/usr/bin/env python3
"""
run_analysis.py
===============
Script Utama Pipeline Pengolahan Data, Uji Statistik, dan Visualisasi Infografis CDW 2026.

Cara Menjalankan:
    python run_analysis.py
"""

import sys
import os
import shutil

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from data_loader import prepare_master_dataset
from statistical_analysis import (
    run_chi_square_battery,
    run_multivariate_logistic_regression,
    run_anova_battery,
    run_early_warning_analysis,
    run_intervention_audit
)
from visualizer import generate_all_visualizations
from insight_generator import export_statistical_tables, generate_comprehensive_reports


def main():
    print("=" * 75)
    print("🚀 PIPELINE ANALISIS DATA & VISUALISASI INFOGRAFIS CDW 2026")
    print("=" * 75)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    figures_dir = os.path.join(base_dir, 'outputs', 'figures')
    tables_dir = os.path.join(base_dir, 'outputs', 'tables')
    reports_dir = os.path.join(base_dir, 'outputs', 'reports')

    # 1. Pemuatan dan Rekayasa Fitur Data
    print("\n[Langkah 1/4] Memuat dan Mengolah Dataset...")
    df, df2, df5 = prepare_master_dataset(base_dir)
    print(f" -> Master Dataset Siap: {len(df):,} baris, {len(df.columns)} kolom.")

    # 2. Pengujian Statistik Inferensial
    print("\n[Langkah 2/4] Menjalankan Uji Statistik Inferensial Lengkap...")
    chi_df = run_chi_square_battery(df)
    or_df, logit_model = run_multivariate_logistic_regression(df)
    anova_df = run_anova_battery(df)
    early_warn = run_early_warning_analysis(df)
    audit_df = run_intervention_audit(df)
    print(" -> Chi-Square, Logistic Regression, ANOVA, & Early Warning selesai.")

    # 3. Pembuatan Seluruh Visualisasi
    print("\n[Langkah 3/4] Memproduksi Visualisasi Infografis Publikasi (300 DPI)...")
    generated_figs = generate_all_visualizations(df, df5, or_df, output_dir=figures_dir)

    # Sinkronisasi visualisasi ke folder 'data/Olah Data/' dan root jika ada
    olah_data_dir = os.path.join(base_dir, 'data', 'Olah Data')
    if os.path.exists(olah_data_dir):
        for fig_path in generated_figs:
            shutil.copy(fig_path, olah_data_dir)
            shutil.copy(fig_path, base_dir)
        print(" -> Seluruh visualisasi disinkronkan ke 'data/Olah Data/' dan direktori utama.")

    # 4. Ekspor Tabel dan Laporan Komprehensif
    print("\n[Langkah 4/4] Mengekspor Tabel Hasil Statistik & Laporan Naratif...")
    export_statistical_tables(df, chi_df, or_df, audit_df, anova_df, early_warn, tables_dir=tables_dir)
    generate_comprehensive_reports(df, chi_df, or_df, audit_df, anova_df, early_warn, reports_dir=reports_dir)

    print("\n" + "=" * 75)
    print("✅ PIPELINE SELESAI DENGAN SUKSES!")
    print(f"📁 Aset Visualisasi: {figures_dir}")
    print(f"📊 Tabel Statistik: {tables_dir}")
    print(f"📑 Dokumen Laporan: {reports_dir}")
    print("=" * 75)


if __name__ == '__main__':
    main()
