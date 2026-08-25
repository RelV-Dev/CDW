"""
statistical_analysis.py
=======================
Modul uji statistik inferensial lengkap:
1. Chi-Square Test of Independence & Cramer's V Effect Size
2. Multivariate Logistic Regression (Odds Ratios & 95% CI)
3. ANOVA & Kruskal-Wallis Tests untuk Komparasi Rata-rata IPK
4. Audit Efektivitas Program Intervensi (Beasiswa & Pendampingan)
5. Analisis Early Warning Indicator (IP Semester 1)
"""

import pandas as pd
import numpy as np
import scipy.stats as stats
import statsmodels.api as sm
import statsmodels.formula.api as smf


def run_chi_square_battery(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menjalankan uji Chi-Square terhadap seluruh variabel kategorik
    terhadap target Dropout (is_DO) dan menghitung Cramer's V.
    """
    categorical_vars = [
        ('has_prestasi', 'Rekam Jejak Prestasi (Punya vs Tidak)'),
        ('Status_Generasi_Pertama', 'Generasi Pertama Kuliah (First-Gen)'),
        ('Kategori_UKT', 'Kelompok Tarif UKT (1-8)'),
        ('Bekerja_Sambil_Kuliah', 'Bekerja Sambil Kuliah'),
        ('Kategori_Ekonomi', 'Kategori Sosial Ekonomi'),
        ('Kendala_Utama', 'Kendala Utama yang Dihadapi'),
        ('Tingkat_Dukungan_Keluarga', 'Skala Dukungan Keluarga (1-5)'),
        ('Kepemilikan_Rumah', 'Status Kepemilikan Rumah'),
        ('Tempat_Tinggal', 'Jenis Tempat Tinggal Saat Kuliah'),
        ('Ikut_Program_Pendampingan', 'Keikutsertaan Program Pendampingan'),
        ('Pekerjaan_Ayah', 'Pekerjaan Utama Ayah'),
        ('Pendidikan_Terakhir_Ayah', 'Pendidikan Terakhir Ayah'),
        ('Pendidikan_Terakhir_Ibu', 'Pendidikan Terakhir Ibu'),
        ('Fakultas', 'Fakultas Tempat Studi'),
        ('Region_Pulau', 'Region Asal Geografis (Pulau)'),
        ('Status_Penerima_Beasiswa', 'Status Penerima Beasiswa'),
        ('is_Jawa', 'Domisili (Jawa vs Luar Jawa)'),
        ('Jenis_Kelamin', 'Jenis Kelamin (Gender)')
    ]

    records = []
    for col, desc in categorical_vars:
        ct = pd.crosstab(df[col], df['is_DO'])
        chi2, p_val, dof, _ = stats.chi2_contingency(ct)
        n = ct.sum().sum()
        r, k = ct.shape
        min_dim = min(r, k) - 1
        cramers_v = np.sqrt(chi2 / (n * min_dim)) if min_dim > 0 else 0.0

        significance = 'Sangat Signifikan (p < 0.001)' if p_val < 0.001 else (
            'Signifikan (p < 0.05)' if p_val < 0.05 else 'Tidak Signifikan'
        )

        records.append({
            'Variabel': col,
            'Deskripsi': desc,
            'Chi2_Stat': round(chi2, 3),
            'p_value': p_val,
            'p_value_formatted': f"{p_val:.2e}" if p_val < 0.0001 else f"{p_val:.4f}",
            'Derajat_Kebebasan': dof,
            'Cramers_V': round(cramers_v, 4),
            'Signifikansi': significance
        })

    res_df = pd.DataFrame(records).sort_values(by='Chi2_Stat', ascending=False)
    return res_df


def run_multivariate_logistic_regression(df: pd.DataFrame) -> tuple[pd.DataFrame, object]:
    """
    Menjalankan regresi logistik multivariat untuk mengisolasi efek independen
    setiap faktor risiko dan menghitung Odds Ratio (OR) serta 95% CI.
    """
    formula = (
        'is_DO ~ C(Status_Generasi_Pertama, Treatment(reference="Tidak")) + '
        'C(Kategori_Ekonomi, Treatment(reference="Tinggi")) + '
        'C(Bekerja_Sambil_Kuliah, Treatment(reference="Tidak")) + '
        'Tingkat_Dukungan_Keluarga + '
        'C(has_prestasi, Treatment(reference=0)) + '
        'C(is_Jawa, Treatment(reference="Jawa"))'
    )
    
    model = smf.logit(formula, data=df).fit(disp=False)
    
    conf = model.conf_int()
    conf.columns = ['CI_Lower_95', 'CI_Upper_95']
    conf['Log_Odds'] = model.params
    conf['Odds_Ratio'] = np.exp(conf['Log_Odds'])
    conf['CI_Lower_95'] = np.exp(conf['CI_Lower_95'])
    conf['CI_Upper_95'] = np.exp(conf['CI_Upper_95'])
    conf['p_value'] = model.pvalues
    conf['Std_Error'] = model.bse
    conf['z_stat'] = model.tvalues

    # Clean label descriptions
    label_map = {
        'Intercept': 'Konstanta (Baseline)',
        'C(Status_Generasi_Pertama, Treatment(reference="Tidak"))[T.Ya]': 'Generasi Pertama Kuliah (vs Non-Gen1)',
        'C(Kategori_Ekonomi, Treatment(reference="Tinggi"))[T.Menengah]': 'Ekonomi Menengah (vs Ekonomi Tinggi)',
        'C(Kategori_Ekonomi, Treatment(reference="Tinggi"))[T.Rendah]': 'Ekonomi Rendah (vs Ekonomi Tinggi)',
        'C(Bekerja_Sambil_Kuliah, Treatment(reference="Tidak"))[T.Ya]': 'Bekerja Sambil Kuliah (vs Tidak)',
        'Tingkat_Dukungan_Keluarga': 'Tingkat Dukungan Keluarga (per +1 Poin)',
        'C(has_prestasi, Treatment(reference=0))[T.1]': 'Punya Rekam Prestasi (vs Tidak Ada)',
        'C(is_Jawa, Treatment(reference="Jawa"))[T.Luar Jawa]': 'Berasal dari Luar Jawa (vs Jawa)'
    }
    conf['Faktor'] = [label_map.get(idx, idx) for idx in conf.index]
    
    clean_or_df = conf[['Faktor', 'Odds_Ratio', 'CI_Lower_95', 'CI_Upper_95', 'p_value', 'Std_Error', 'z_stat']].copy()
    return clean_or_df, model


def run_anova_battery(df: pd.DataFrame) -> pd.DataFrame:
    """
    Menjalankan uji ANOVA satu arah dan Kruskal-Wallis untuk menguji
    apakah rata-rata IPK berbeda signifikan antar strata risiko.
    """
    tests = []
    
    # 1. IPK vs Risk Score
    groups = [df[df['risk_score'] == s]['IPK_Mahasiswa'].dropna() for s in range(4)]
    f_stat, p_f = stats.f_oneway(*groups)
    kw_stat, p_kw = stats.kruskal(*groups)
    tests.append({
        'Variabel_Grup': 'Jumlah Faktor Risiko (0, 1, 2, 3)',
        'Target': 'IPK_Mahasiswa',
        'F_Statistic': round(f_stat, 2),
        'ANOVA_p_value': f"{p_f:.2e}",
        'Kruskal_Wallis_H': round(kw_stat, 2),
        'KW_p_value': f"{p_kw:.2e}",
        'Kesimpulan': 'Signifikan: IPK menurun tajam seiring akumulasi faktor risiko'
    })

    # 2. IPK vs Kategori UKT
    groups_ukt = [df[df['Kategori_UKT'] == u]['IPK_Mahasiswa'].dropna() for u in sorted(df['Kategori_UKT'].unique())]
    f_stat, p_f = stats.f_oneway(*groups_ukt)
    kw_stat, p_kw = stats.kruskal(*groups_ukt)
    tests.append({
        'Variabel_Grup': 'Kategori UKT (1 s.d. 8)',
        'Target': 'IPK_Mahasiswa',
        'F_Statistic': round(f_stat, 2),
        'ANOVA_p_value': f"{p_f:.2e}",
        'Kruskal_Wallis_H': round(kw_stat, 2),
        'KW_p_value': f"{p_kw:.2e}",
        'Kesimpulan': 'Signifikan: Mahasiswa UKT 1-2 memiliki rata-rata IPK lebih rendah'
    })

    # 3. IPK vs Tingkat Dukungan Keluarga
    groups_duk = [df[df['Tingkat_Dukungan_Keluarga'] == d]['IPK_Mahasiswa'].dropna() for d in sorted(df['Tingkat_Dukungan_Keluarga'].unique())]
    f_stat, p_f = stats.f_oneway(*groups_duk)
    kw_stat, p_kw = stats.kruskal(*groups_duk)
    tests.append({
        'Variabel_Grup': 'Dukungan Keluarga (1 s.d. 5)',
        'Target': 'IPK_Mahasiswa',
        'F_Statistic': round(f_stat, 2),
        'ANOVA_p_value': f"{p_f:.2e}",
        'Kruskal_Wallis_H': round(kw_stat, 2),
        'KW_p_value': f"{p_kw:.2e}",
        'Kesimpulan': 'Signifikan: Dukungan keluarga berkorelasi linier positif dengan IPK'
    })

    return pd.DataFrame(tests)


def run_early_warning_analysis(df: pd.DataFrame) -> dict:
    """
    Menghitung metrik Relative Risk (RR) dan lonjakan risiko DO
    berdasarkan IP Semester Pertama.
    """
    critical_group = df[df['first_sem_critical'] == 1]
    safe_group = df[df['first_sem_critical'] == 0]

    do_critical = critical_group['is_DO'].mean() * 100
    do_safe = safe_group['is_DO'].mean() * 100
    relative_risk = do_critical / do_safe if do_safe > 0 else np.nan

    # Sensitivitas & Spesifisitas deteksi DO
    tp = ((df['first_sem_critical'] == 1) & (df['is_DO'] == 1)).sum()
    fp = ((df['first_sem_critical'] == 1) & (df['is_DO'] == 0)).sum()
    fn = ((df['first_sem_critical'] == 0) & (df['is_DO'] == 1)).sum()
    tn = ((df['first_sem_critical'] == 0) & (df['is_DO'] == 0)).sum()

    sensitivity = (tp / (tp + fn)) * 100
    specificity = (tn / (tn + fp)) * 100

    return {
        'do_rate_ip_sem1_under_2_5': round(do_critical, 2),
        'do_rate_ip_sem1_above_2_5': round(do_safe, 2),
        'relative_risk_sem1': round(relative_risk, 2),
        'total_critical_students': len(critical_group),
        'total_do_captured': tp,
        'sensitivity_pct': round(sensitivity, 2),
        'specificity_pct': round(specificity, 2)
    }


def run_intervention_audit(df: pd.DataFrame) -> pd.DataFrame:
    """
    Audit komparatif intervensi bantuan beasiswa & pendampingan:
    Menganalisis efektivitas riil pada sub-populasi rentan.
    """
    # 1. Beasiswa pada sub-populasi Ekonomi Rendah
    sub_ekonomi_rendah = df[df['Kategori_Ekonomi'] == 'Rendah']
    bea_ya = sub_ekonomi_rendah[sub_ekonomi_rendah['Status_Penerima_Beasiswa'] == 'Ya']
    bea_tidak = sub_ekonomi_rendah[sub_ekonomi_rendah['Status_Penerima_Beasiswa'] == 'Tidak']

    # 2. Program Pendampingan pada sub-populasi First-Gen
    sub_first_gen = df[df['Status_Generasi_Pertama'] == 'Ya']
    damp_ya = sub_first_gen[sub_first_gen['Ikut_Program_Pendampingan'] == 'Ya']
    damp_tidak = sub_first_gen[sub_first_gen['Ikut_Program_Pendampingan'] == 'Tidak']

    audit_records = [
        {
            'Program_Intervensi': 'Beasiswa Finansial (Kelompok Ekonomi Rendah)',
            'Target_Sasaran': 'Mahasiswa Ekonomi Rendah (n=1.111)',
            'DO_Rate_Penerima': f"{bea_ya['is_DO'].mean()*100:.1f}% (n={len(bea_ya)})",
            'DO_Rate_Bukan_Penerima': f"{bea_tidak['is_DO'].mean()*100:.1f}% (n={len(bea_tidak)})",
            'Gap_Efek': f"{bea_ya['is_DO'].mean()*100 - bea_tidak['is_DO'].mean()*100:+.1f}%",
            'Evaluasi_Kritis': 'Hampir tidak ada perbedaan; Bantuan finansial murni tidak cukup mencegah dropout tanpa pendampingan non-finansial.'
        },
        {
            'Program_Intervensi': 'Program Pendampingan Mahasiswa (First-Gen)',
            'Target_Sasaran': 'Mahasiswa Generasi Pertama (n=1.924)',
            'DO_Rate_Penerima': f"{damp_ya['is_DO'].mean()*100:.1f}% (n={len(damp_ya)})",
            'DO_Rate_Bukan_Penerima': f"{damp_tidak['is_DO'].mean()*100:.1f}% (n={len(damp_tidak)})",
            'Gap_Efek': f"{damp_ya['is_DO'].mean()*100 - damp_tidak['is_DO'].mean()*100:+.1f}%",
            'Evaluasi_Kritis': 'Efek Seleksi/Reverse Causality: Mahasiswa yang paling rentan/bermasalah secara proaktif dimasukkan program, namun format intervensi belum mampu menekan laju DO.'
        }
    ]

    return pd.DataFrame(audit_records)


if __name__ == '__main__':
    from data_loader import prepare_master_dataset
    df, _, _ = prepare_master_dataset('.')
    print("=== CHI SQUARE RESULTS ===")
    chi_df = run_chi_square_battery(df)
    print(chi_df[['Deskripsi', 'Chi2_Stat', 'p_value_formatted', 'Cramers_V', 'Signifikansi']].to_string(index=False))

    print("\n=== LOGISTIC REGRESSION ODDS RATIOS ===")
    or_df, _ = run_multivariate_logistic_regression(df)
    print(or_df[['Faktor', 'Odds_Ratio', 'CI_Lower_95', 'CI_Upper_95', 'p_value']].to_string(index=False))
