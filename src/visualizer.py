"""
visualizer.py
=============
Modul visualisasi data infografis tingkat kompetisi (300 DPI / publikasi).
Memproduksi 11 aset visualisasi infografis:
- Aset Poster Utama
- Trajektori IPK Longitudinal
- Matriks Risiko & Komposisi
- Peta Geografis & Fakultas
- Scatter IPK vs Masa Studi
- Stacked Bar Interseksional
- Kesenjangan Kesempatan (Prestasi & Beasiswa)
- Dashboard Eksekutif 8-Panel
- Early Warning Indicator (Semester 1)
- Gradien UKT & Pendidikan Orang Tua
- Forest Plot Odds Ratio Regresi Logistik
"""

import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings('ignore')

# ─── PALET WARNA INFOGRAFIS MODERN ─────────────────────────────────────────────
BG      = '#0D1117'   # GitHub dark / canvas background
CARD    = '#161B22'   # Card background
ACCENT1 = '#E63946'   # Crimson red — bahaya / risiko tinggi / DO
ACCENT2 = '#F4A261'   # Amber orange — peringatan / waspada
ACCENT3 = '#2EC4B6'   # Teal cyan — aman / lulus / protektif
ACCENT4 = '#A8DADC'   # Light ice blue — netral / informatif
WHITE   = '#F1FAEE'   # Teks utama
GREY    = '#8B949E'   # Teks sekunder / anotasi
GOLD    = '#FFD700'   # Aksen sorotan / prestasi
BORDER  = '#30363D'   # Garis batas / grid


def setup_dark_ax(ax):
    """Menyiapkan styling dark-mode seragam untuk satu axes."""
    ax.set_facecolor(CARD)
    ax.tick_params(colors=WHITE, labelsize=10)
    ax.xaxis.label.set_color(WHITE)
    ax.yaxis.label.set_color(WHITE)
    ax.title.set_color(WHITE)
    for spine in ax.spines.values():
        spine.set_color(BORDER)


def plot_viz_01_infografis_utama(df: pd.DataFrame, output_dir: str):
    """VIZ 01: Poster Utama Infografis 'Risiko Berlapis'."""
    fig = plt.figure(figsize=(20, 28), facecolor=BG)
    fig.text(0.5, 0.978, '⚠  RISIKO BERLAPIS', ha='center', va='top',
             fontsize=40, fontweight='bold', color=ACCENT1)
    fig.text(0.5, 0.963, 'Siapa yang Paling Rentan Putus Kuliah di Perguruan Tinggi?',
             ha='center', va='top', fontsize=21, color=WHITE)
    fig.text(0.5, 0.951, 'Analisis Komprehensif 5.000 Mahasiswa · Dataset CDW 2026 · Uji Statistik Signifikan (p < 0.001)',
             ha='center', va='top', fontsize=13, color=GREY)

    gs = GridSpec(3, 3, figure=fig, top=0.938, bottom=0.04, left=0.05, right=0.97,
                  hspace=0.40, wspace=0.30)

    # ── 1A: Staircase DO rate per risk score ──────────────────────────────
    ax1 = fig.add_subplot(gs[0, :2])
    setup_dark_ax(ax1)
    
    risk_summary = df.groupby('risk_score').agg(
        n=('is_DO', 'count'),
        do_rate=('is_DO', lambda x: x.mean() * 100),
        ipk_mean=('IPK_Mahasiswa', 'mean')
    ).reset_index()

    x = np.arange(len(risk_summary))
    bar_colors = [ACCENT3, ACCENT4, ACCENT2, ACCENT1]
    labels = ['0 Faktor\n(Aman)', '1 Faktor\n(Rendah)', '2 Faktor\n(Moderat)', '3 Faktor\n(Kritis)']

    bars = ax1.bar(x, risk_summary['do_rate'], color=bar_colors, width=0.62, edgecolor='none', zorder=3)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=12, color=WHITE)
    ax1.set_ylabel('Tingkat DO (%)', color=WHITE, fontsize=12)
    ax1.set_title('Akumulasi Faktor Risiko Memicu Lonjakan DO Eksponensial',
                  color=WHITE, fontsize=15, fontweight='bold', pad=12)
    ax1.set_ylim(0, 20)
    ax1.grid(axis='y', color=BORDER, linewidth=0.7, zorder=0)

    for i, (bar, do_val, n_val) in enumerate(zip(bars, risk_summary['do_rate'], risk_summary['n'])):
        ax1.text(bar.get_x() + bar.get_width()/2, do_val + 0.4,
                 f'{do_val:.1f}%', ha='center', va='bottom',
                 fontsize=14, fontweight='bold', color=bar_colors[i])
        ax1.text(bar.get_x() + bar.get_width()/2, -1.3,
                 f'n={n_val:,}', ha='center', va='top', fontsize=10, color=GREY)

    # Anotasi 13x lonjakan
    ax1.annotate('', xy=(3.25, 14.3), xytext=(0.25, 1.1),
                 arrowprops=dict(arrowstyle='->', color=ACCENT1, lw=2.5, connectionstyle='arc3,rad=-0.2'))
    ax1.text(2.1, 11.5, '13× Lebih Rentan DO!\n(1.1% → 14.3%)', color=ACCENT1,
             fontsize=13, fontweight='bold', ha='center', style='italic')

    # Line overlay IPK
    ax1b = ax1.twinx()
    ax1b.plot(x, risk_summary['ipk_mean'], color=GOLD, linewidth=3, marker='o', markersize=9, zorder=5)
    for i, ipk in enumerate(risk_summary['ipk_mean']):
        ax1b.text(x[i], ipk + 0.02, f'IPK {ipk:.2f}', ha='center', va='bottom',
                  fontsize=11, color=GOLD, fontweight='bold')
    ax1b.set_ylim(2.2, 3.9)
    ax1b.set_ylabel('Rata-rata IPK', color=GOLD, fontsize=12)
    ax1b.tick_params(colors=GOLD)
    ax1b.spines['right'].set_color(GOLD)

    # ── 1B: Headline stat cards ──────────────────────────────────────────
    ax_cards = fig.add_subplot(gs[0, 2])
    ax_cards.set_xlim(0, 1)
    ax_cards.set_ylim(0, 1)
    ax_cards.axis('off')
    ax_cards.set_facecolor(BG)

    cards = [
        ('8.3×', 'Kesenjangan Ekonomi:\nEkonomi Rendah (9.1%)\nvs Ekonomi Tinggi (1.1%)', ACCENT1),
        ('4.5×', 'Generasi Pertama Kuliah:\nFirst-Gen (8.1%)\nvs Non-First-Gen (1.8%)', ACCENT2),
        ('3.7×', 'Bekerja Sambil Kuliah:\nBekerja (9.2%)\nvs Tidak Bekerja (2.5%)', ACCENT4),
    ]
    card_ys = [0.70, 0.37, 0.04]
    for (num, label, col), cy in zip(cards, card_ys):
        rect = FancyBboxPatch((0.04, cy), 0.92, 0.28, boxstyle="round,pad=0.02",
                              facecolor=CARD, edgecolor=col, linewidth=2.5)
        ax_cards.add_patch(rect)
        ax_cards.text(0.50, cy + 0.20, num, ha='center', va='center',
                      fontsize=32, fontweight='bold', color=col)
        ax_cards.text(0.50, cy + 0.07, label, ha='center', va='center',
                      fontsize=10, color=WHITE, multialignment='center')

    # ── 1C: Kendala Utama Gen1 vs Non-Gen1 ────────────────────────────────
    ax2 = fig.add_subplot(gs[1, :2])
    setup_dark_ax(ax2)

    kendala_ct = pd.crosstab(df['Kendala_Utama'], df['Status_Generasi_Pertama'], normalize='columns') * 100
    kendala_cat = ['Finansial', 'Akademik', 'Adaptasi', 'Sosial']
    gen1_pct = [kendala_ct.loc[k, 'Ya'] for k in kendala_cat]
    nong1_pct = [kendala_ct.loc[k, 'Tidak'] for k in kendala_cat]
    
    x2 = np.arange(len(kendala_cat))
    w = 0.35
    ax2.bar(x2 - w/2, nong1_pct, w, label='Non-First-Gen (n=3.076)', color=ACCENT3, alpha=0.9)
    ax2.bar(x2 + w/2, gen1_pct, w, label='First-Gen (n=1.924)', color=ACCENT1, alpha=0.9)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(kendala_cat, fontsize=12, color=WHITE)
    ax2.set_ylabel('% Mahasiswa di Kelompok', color=WHITE, fontsize=12)
    ax2.set_title('Akar Masalah: Mahasiswa First-Gen Terjepit Kendala Finansial (2.3× Lipat)',
                  color=WHITE, fontsize=14, fontweight='bold', pad=12)
    ax2.grid(axis='y', color=BORDER, linewidth=0.7, zorder=0)
    ax2.legend(fontsize=11, facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE, loc='upper right')

    # Highlight anotasi finansial
    ax2.annotate(f'50.2%\n(Gen1)', xy=(0 + w/2, gen1_pct[0]), xytext=(0.4, 46),
                 fontsize=11, color=ACCENT1, fontweight='bold',
                 arrowprops=dict(arrowstyle='->', color=ACCENT1, lw=1.8))
    ax2.annotate(f'22.2%\n(Non-Gen1)', xy=(0 - w/2, nong1_pct[0]), xytext=(-0.35, 32),
                 fontsize=11, color=ACCENT3, fontweight='bold',
                 arrowprops=dict(arrowstyle='->', color=ACCENT3, lw=1.8))

    # ── 1D: Dukungan Keluarga vs DO ──────────────────────────────────────
    ax3 = fig.add_subplot(gs[1, 2])
    setup_dark_ax(ax3)

    duk_summary = df.groupby('Tingkat_Dukungan_Keluarga')['is_DO'].agg(
        do_rate=lambda x: x.mean() * 100
    ).reset_index()
    d_labels = ['1★\n(Sangat Rendah)', '2★', '3★', '4★', '5★\n(Sangat Tinggi)']
    d_colors = [ACCENT1, '#E07070', ACCENT2, ACCENT4, ACCENT3]
    bars3 = ax3.barh(range(5), duk_summary['do_rate'], color=d_colors, edgecolor='none', height=0.6)
    ax3.set_yticks(range(5))
    ax3.set_yticklabels(d_labels, fontsize=10, color=WHITE)
    ax3.set_xlabel('DO Rate (%)', color=WHITE, fontsize=11)
    ax3.set_title('Dukungan Keluarga:\nFaktor Protektif Terkuat (6×)', color=WHITE,
                  fontsize=13, fontweight='bold', pad=8)
    ax3.grid(axis='x', color=BORDER, linewidth=0.7, zorder=0)
    for bar, val in zip(bars3, duk_summary['do_rate']):
        ax3.text(val + 0.2, bar.get_y() + bar.get_height()/2,
                 f'{val:.1f}%', va='center', fontsize=11, fontweight='bold', color=WHITE)

    # ── 1E: Panel Efektivitas Intervensi ──────────────────────────────────
    ax4 = fig.add_subplot(gs[2, :])
    ax4.set_facecolor(CARD)
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 1)
    ax4.axis('off')

    ax4.text(5, 0.93, '⚡ Audit Intervensi Kampus: Mengapa Program Saat Ini Belum Cukup Menyelamatkan?',
             ha='center', fontsize=16, fontweight='bold', color=WHITE)

    # Box Beasiswa
    rect_b = FancyBboxPatch((0.1, 0.05), 2.2, 0.78, boxstyle="round,pad=0.03",
                            facecolor='#1C2128', edgecolor=ACCENT2, lw=2)
    ax4.add_patch(rect_b)
    ax4.text(1.2, 0.76, '💰 BEASISWA FINANSIAL', ha='center', fontsize=12, fontweight='bold', color=ACCENT2)
    ax4.text(1.2, 0.62, 'Sub-Populasi Ekonomi Rendah', ha='center', fontsize=10, color=GREY)
    ax4.text(1.2, 0.48, 'Penerima:  9.0% DO', ha='center', fontsize=12, color=ACCENT1)
    ax4.text(1.2, 0.35, 'Non-Penerima: 9.2% DO', ha='center', fontsize=12, color=ACCENT3)
    ax4.text(1.2, 0.17, 'Bantuan tunai saja\nbelum cukup tanpa\npendampingan non-finansial!',
             ha='center', fontsize=10, color=ACCENT2, fontweight='bold', style='italic')

    # Box Pendampingan
    rect_p = FancyBboxPatch((2.9, 0.05), 2.2, 0.78, boxstyle="round,pad=0.03",
                            facecolor='#1C2128', edgecolor=ACCENT2, lw=2)
    ax4.add_patch(rect_p)
    ax4.text(4.0, 0.76, '🤝 PENDAMPINGAN', ha='center', fontsize=12, fontweight='bold', color=ACCENT2)
    ax4.text(4.0, 0.62, 'Sub-Populasi First-Gen', ha='center', fontsize=10, color=GREY)
    ax4.text(4.0, 0.48, 'Ikut:     8.5% DO', ha='center', fontsize=12, color=ACCENT1)
    ax4.text(4.0, 0.35, 'Tidak Ikut: 7.5% DO', ha='center', fontsize=12, color=ACCENT3)
    ax4.text(4.0, 0.17, 'Bias Seleksi: Mahasiswa\npaling bermasalah baru\ndirangkul saat sudah krisis!',
             ha='center', fontsize=10, color=ACCENT2, fontweight='bold', style='italic')

    # Box Dukungan Keluarga
    rect_d = FancyBboxPatch((5.7, 0.05), 2.2, 0.78, boxstyle="round,pad=0.03",
                            facecolor='#1C2128', edgecolor=ACCENT3, lw=2.5)
    ax4.add_patch(rect_d)
    ax4.text(6.8, 0.76, '❤ DUKUNGAN KELUARGA', ha='center', fontsize=12, fontweight='bold', color=ACCENT3)
    ax4.text(6.8, 0.62, 'Gradien Dosis-Respons Riil', ha='center', fontsize=10, color=GREY)
    ax4.text(6.8, 0.48, 'Dukungan Rendah: 11.6% DO', ha='center', fontsize=11, color=ACCENT1)
    ax4.text(6.8, 0.35, 'Dukungan Tinggi:  1.8% DO', ha='center', fontsize=11, color=ACCENT3)
    ax4.text(6.8, 0.17, 'Faktor Protektif Nyata!\nPerlu jembatan komunikasi\nkampus & orang tua.',
             ha='center', fontsize=10, color=ACCENT3, fontweight='bold', style='italic')

    # Box Prestasi
    rect_pr = FancyBboxPatch((8.5, 0.05), 1.4, 0.78, boxstyle="round,pad=0.03",
                             facecolor='#1C2128', edgecolor=GOLD, lw=2)
    ax4.add_patch(rect_pr)
    ax4.text(9.2, 0.76, '🏆 PRESTASI', ha='center', fontsize=12, fontweight='bold', color=GOLD)
    ax4.text(9.2, 0.58, 'Punya Prestasi:\n1.2% DO', ha='center', fontsize=11, color=ACCENT3)
    ax4.text(9.2, 0.32, 'Tanpa Prestasi:\n7.9% DO', ha='center', fontsize=11, color=ACCENT1)
    ax4.text(9.2, 0.14, 'Gap 6.6× Lipat!', ha='center', fontsize=10, color=GOLD, fontweight='bold')

    out_path = os.path.join(output_dir, 'viz_01_infografis_utama.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG, edgecolor='none')
    plt.close()
    return out_path


def plot_viz_02_trajektori_ipk(df: pd.DataFrame, df5: pd.DataFrame, output_dir: str):
    """VIZ 02: Trajektori IPK Longitudinal Semester 1-10."""
    df5m = df5.merge(df[['ID_Mahasiswa', 'risk_score']], on='ID_Mahasiswa')
    ipk_traj = df5m.groupby(['risk_score', 'Semester_Ke'])['IPK_Kumulatif'].mean().reset_index()

    fig, ax = plt.subplots(figsize=(14, 7), facecolor=BG)
    setup_dark_ax(ax)

    colors_traj = [ACCENT3, ACCENT4, ACCENT2, ACCENT1]
    labels_traj = ['0 Faktor Risiko (Aman)', '1 Faktor Risiko (Rendah)', '2 Faktor Risiko (Moderat)', '3 Faktor Risiko (Kritis)']

    for score, col, lbl in zip(range(4), colors_traj, labels_traj):
        sub = ipk_traj[(ipk_traj['risk_score'] == score) & (ipk_traj['Semester_Ke'] <= 10)]
        ax.plot(sub['Semester_Ke'], sub['IPK_Kumulatif'], color=col,
                linewidth=3.5, marker='o', markersize=7, label=lbl, zorder=3)
        if not sub.empty:
            last = sub.iloc[-1]
            ax.text(last['Semester_Ke'] + 0.15, last['IPK_Kumulatif'],
                    f"{last['IPK_Kumulatif']:.2f}", color=col, fontsize=11, fontweight='bold', va='center')

    # Shade the gap between 0 and 3
    top_sub = ipk_traj[(ipk_traj['risk_score'] == 0) & (ipk_traj['Semester_Ke'] <= 10)]
    bot_sub = ipk_traj[(ipk_traj['risk_score'] == 3) & (ipk_traj['Semester_Ke'] <= 10)]
    common_sem = sorted(set(top_sub['Semester_Ke']) & set(bot_sub['Semester_Ke']))
    top_vals = [top_sub[top_sub['Semester_Ke'] == s]['IPK_Kumulatif'].values[0] for s in common_sem]
    bot_vals = [bot_sub[bot_sub['Semester_Ke'] == s]['IPK_Kumulatif'].values[0] for s in common_sem]
    ax.fill_between(common_sem, bot_vals, top_vals, alpha=0.15, color=ACCENT1, label='Celah Risiko Struktural')

    ax.set_xlabel('Semester Ke-', color=WHITE, fontsize=13)
    ax.set_ylabel('Rata-rata IPK Kumulatif', color=WHITE, fontsize=13)
    ax.set_title('Trajektori IPK Longitudinal: Kesenjangan Sudah Terbentuk Sejak Semester 1',
                 color=WHITE, fontsize=15, fontweight='bold', pad=14)
    ax.set_xticks(range(1, 11))
    ax.set_ylim(2.3, 3.85)
    ax.grid(color=BORDER, linewidth=0.7, zorder=0)
    ax.legend(fontsize=11, facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE, loc='lower right')

    fig.text(0.5, 0.01, 'Sumber: Dataset CDW 2026 · Riwayat 25.099 Nilai Semester Mahasiswa',
             ha='center', color=GREY, fontsize=10)
    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_02_trajektori_ipk.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_03_matriks_risiko_heatmap(df: pd.DataFrame, output_dir: str):
    """VIZ 03: Heatmap Matriks Risiko & Komposisi Populasi."""
    fig, axes = plt.subplots(1, 2, figsize=(16, 6.5), facecolor=BG)

    # 3A: Heatmap Ekonomi × First-Gen
    pivot = df.groupby(['Kategori_Ekonomi', 'Status_Generasi_Pertama'])['is_DO'].mean() * 100
    pivot = pivot.unstack().loc[['Rendah', 'Menengah', 'Tinggi']]

    ax = axes[0]
    setup_dark_ax(ax)
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list('danger_map', [ACCENT3, ACCENT2, ACCENT1])
    mat = pivot.values
    im = ax.imshow(mat, cmap=cmap, aspect='auto', vmin=0, vmax=16)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(['Non-Generasi Pertama', 'Generasi Pertama'], color=WHITE, fontsize=12)
    ax.set_yticks([0, 1, 2])
    ax.set_yticklabels(['Ekonomi Rendah', 'Ekonomi Menengah', 'Ekonomi Tinggi'], color=WHITE, fontsize=12)
    ax.set_title('DO Rate (%) — Matriks Interseksi\nStatus Ekonomi × Generasi Kuliah',
                 color=WHITE, fontsize=14, fontweight='bold', pad=10)

    for i in range(3):
        for j in range(2):
            val = mat[i, j]
            ax.text(j, i, f'{val:.1f}%', ha='center', va='center',
                    fontsize=18, fontweight='bold', color='white' if val > 6.5 else BG)

    cbar = plt.colorbar(im, ax=ax)
    cbar.ax.yaxis.set_tick_params(color=WHITE)
    cbar.outline.set_edgecolor(BORDER)
    plt.setp(plt.getp(cbar.ax.axes, 'yticklabels'), color=WHITE)

    # 3B: Komposisi Populasi
    ax2 = axes[1]
    setup_dark_ax(ax2)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')
    ax2.set_title('Komposisi Populasi Mahasiswa Berdasarkan Beban Risiko',
                  color=WHITE, fontsize=14, fontweight='bold', pad=10)

    risk_counts = df['risk_score'].value_counts().sort_index()
    total = len(df)
    risk_pcts = [c/total*100 for c in risk_counts]
    risk_cols = [ACCENT3, ACCENT4, ACCENT2, ACCENT1]
    risk_labs = ['0 Faktor (46.9%)', '1 Faktor (28.5%)', '2 Faktor (17.1%)', '3 Faktor (7.5%)']
    risk_do = df.groupby('risk_score')['is_DO'].mean() * 100

    ys = [8.2, 6.2, 4.2, 2.2]
    for cnt, pct, col, lbl, do_r, y in zip(risk_counts, risk_pcts, risk_cols, risk_labs, risk_do, ys):
        width = pct / 10
        rect = FancyBboxPatch((0.4, y - 0.7), width, 1.3, boxstyle="round,pad=0.05",
                              facecolor=col, edgecolor='none', alpha=0.9)
        ax2.add_patch(rect)
        ax2.text(0.4 + width + 0.25, y, f'{cnt:,} mhs ({pct:.1f}%)\nDO Rate: {do_r:.1f}%',
                 va='center', fontsize=11, color=WHITE)
        ax2.text(0.2, y, lbl, va='center', fontsize=10, color=WHITE, ha='right')

    fig.suptitle('Matriks Interseksionalitas Risiko Putus Kuliah', color=WHITE,
                 fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_03_matriks_risiko_heatmap.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_04_peta_provinsi_fakultas(df: pd.DataFrame, output_dir: str):
    """VIZ 04: Peta Risiko Provinsi dan Fakultas."""
    fig, axes = plt.subplots(1, 2, figsize=(18, 8), facecolor=BG)
    fig.suptitle('Peta Sebaran Risiko: Provinsi Asal & Fakultas dengan Laju DO Tertinggi',
                 color=WHITE, fontsize=17, fontweight='bold', y=1.02)

    # 4A: Top 12 Provinsi
    prov_summary = df.groupby('Provinsi_Asal').agg(
        do_rate=('is_DO', lambda x: x.mean() * 100),
        n=('is_DO', 'count')
    ).reset_index().nlargest(12, 'do_rate').sort_values('do_rate', ascending=True)

    ax1 = axes[0]
    setup_dark_ax(ax1)
    p_colors = [ACCENT1 if x >= 7 else ACCENT2 if x >= 5 else ACCENT4 for x in prov_summary['do_rate']]
    bars1 = ax1.barh(prov_summary['Provinsi_Asal'], prov_summary['do_rate'], color=p_colors, edgecolor='none')
    ax1.set_xlabel('DO Rate (%)', color=WHITE, fontsize=12)
    ax1.set_title('12 Provinsi dengan DO Rate Tertinggi (Dominasi Luar Jawa)',
                  color=WHITE, fontsize=13, fontweight='bold')
    ax1.grid(axis='x', color=BORDER, linewidth=0.7, zorder=0)
    for bar, val, n in zip(bars1, prov_summary['do_rate'], prov_summary['n']):
        ax1.text(val + 0.15, bar.get_y() + bar.get_height()/2,
                 f'{val:.1f}% (n={n})', va='center', fontsize=10, color=WHITE)

    # 4B: Fakultas Lollipop
    fak_summary = df.groupby('Fakultas')['is_DO'].agg(
        do_rate=lambda x: x.mean() * 100,
        n='count'
    ).reset_index().sort_values('do_rate', ascending=True)

    ax2 = axes[1]
    setup_dark_ax(ax2)
    f_colors = [ACCENT1 if x >= 5 else ACCENT2 if x >= 4 else ACCENT3 for x in fak_summary['do_rate']]
    ax2.hlines(fak_summary['Fakultas'], 0, fak_summary['do_rate'], color=BORDER, linewidth=2, zorder=1)
    ax2.scatter(fak_summary['do_rate'], fak_summary['Fakultas'], color=f_colors, s=160, zorder=3)

    avg_do = df['is_DO'].mean() * 100
    ax2.axvline(avg_do, color=GOLD, linestyle='--', linewidth=1.8, zorder=2)
    ax2.text(avg_do + 0.1, -0.6, f'Rata-rata Kampus ({avg_do:.1f}%)', color=GOLD, fontsize=10)

    ax2.set_xlabel('DO Rate (%)', color=WHITE, fontsize=12)
    ax2.set_title('Sebaran DO Rate Lintas 15 Fakultas', color=WHITE, fontsize=13, fontweight='bold')
    ax2.grid(axis='x', color=BORDER, linewidth=0.7, zorder=0)
    for val, fak in zip(fak_summary['do_rate'], fak_summary['Fakultas']):
        ax2.text(val + 0.15, fak, f'{val:.1f}%', va='center', fontsize=9.5, color=WHITE)

    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_04_peta_provinsi_fakultas.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_05_scatter_ipk_masastudi(df: pd.DataFrame, output_dir: str):
    """VIZ 05: Scatter IPK vs Masa Studi."""
    fig, ax = plt.subplots(figsize=(14, 8), facecolor=BG)
    setup_dark_ax(ax)

    colors_scatter = [ACCENT3, ACCENT4, ACCENT2, ACCENT1]
    labels_scatter = ['0 Faktor Risiko', '1 Faktor Risiko', '2 Faktor Risiko', '3 Faktor Risiko']
    alpha_vals = [0.25, 0.35, 0.45, 0.60]
    size_vals = [20, 28, 36, 48]

    for score, col, lbl, alph, sz in zip(range(4), colors_scatter, labels_scatter, alpha_vals, size_vals):
        sub = df[df['risk_score'] == score]
        ax.scatter(sub['Masa_Studi_Semester'], sub['IPK_Mahasiswa'],
                   c=col, s=sz, alpha=alph, label=lbl, zorder=3)

    # Highlight Mahasiswa DO
    do_students = df[df['is_DO'] == 1]
    ax.scatter(do_students['Masa_Studi_Semester'], do_students['IPK_Mahasiswa'],
               c=ACCENT1, s=75, marker='X', alpha=0.95, label='Mahasiswa DO/Non-Aktif (n=209)',
               zorder=5, edgecolors='white', lw=0.6)

    ax.axhline(2.0, color=ACCENT1, linestyle='--', linewidth=1.5, alpha=0.7)
    ax.text(0.5, 2.03, '← Ambang Batas Minimum IPK (2.00)', color=ACCENT1, fontsize=10)

    ax.set_xlabel('Masa Studi (Semester)', color=WHITE, fontsize=13)
    ax.set_ylabel('IPK Mahasiswa', color=WHITE, fontsize=13)
    ax.set_title('Distribusi IPK vs Masa Studi: Konsentrasi Titik Kritis Dropout',
                 color=WHITE, fontsize=15, fontweight='bold', pad=12)
    ax.grid(color=BORDER, linewidth=0.5, zorder=0)
    ax.legend(fontsize=11, facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE, loc='upper right')

    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_05_scatter_ipk_masastudi.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_06_status_distribusi_kelompok(df: pd.DataFrame, output_dir: str):
    """VIZ 06: Stacked Bar 100% Status Mahasiswa Interseksional."""
    df['kelompok'] = df['Status_Generasi_Pertama'] + ' Gen1 / ' + df['Kategori_Ekonomi']
    status_order = ['Lulus', 'Aktif', 'Cuti', 'Non-Aktif/DO']
    status_colors = [ACCENT3, ACCENT4, ACCENT2, ACCENT1]

    grp_counts = df.groupby(['kelompok', 'Status_Mahasiswa']).size().unstack(fill_value=0)
    grp_pct = grp_counts.div(grp_counts.sum(axis=1), axis=0) * 100
    grp_pct = grp_pct.sort_values(by='Non-Aktif/DO', ascending=True)

    for s in status_order:
        if s not in grp_pct.columns:
            grp_pct[s] = 0
    grp_pct = grp_pct[status_order]

    fig, ax = plt.subplots(figsize=(16, 8), facecolor=BG)
    setup_dark_ax(ax)

    bottom = np.zeros(len(grp_pct))
    for status, col in zip(status_order, status_colors):
        vals = grp_pct[status].values
        bars = ax.barh(range(len(grp_pct)), vals, left=bottom, color=col, label=status, alpha=0.9)
        for i, (v, b) in enumerate(zip(vals, bottom)):
            if v > 6:
                ax.text(b + v/2, i, f'{v:.1f}%', ha='center', va='center',
                        fontsize=10, color=BG, fontweight='bold')
        bottom += vals

    ax.set_yticks(range(len(grp_pct)))
    ax.set_yticklabels(grp_pct.index, fontsize=11, color=WHITE)
    ax.set_xlabel('Proporsi Status Mahasiswa (%)', color=WHITE, fontsize=12)
    ax.set_title('Distribusi Status Mahasiswa Lintas Segmen Generasi & Ekonomi\n(Diurutkan dari DO Terendah ke Tertinggi)',
                 color=WHITE, fontsize=14, fontweight='bold', pad=12)
    ax.grid(axis='x', color=BORDER, linewidth=0.5, zorder=0)
    ax.legend(fontsize=11, facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE,
              loc='upper right', bbox_to_anchor=(1.16, 1))

    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_06_status_distribusi_kelompok.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_07_kesenjangan_kesempatan(df: pd.DataFrame, output_dir: str):
    """VIZ 07: Donut & Bar Kesenjangan Kesempatan (Prestasi & Beasiswa)."""
    fig, axes = plt.subplots(1, 3, figsize=(18, 6.5), facecolor=BG)
    fig.suptitle('Kesenjangan Akses & Peluang: Mahasiswa Generasi Pertama Tertinggal Jauh',
                 color=WHITE, fontsize=16, fontweight='bold', y=1.02)

    # 7A: Donut Prestasi
    ax1 = axes[0]
    ax1.set_facecolor(BG)
    for grp, col, r in [('Tidak', ACCENT3, 1.0), ('Ya', ACCENT1, 0.76)]:
        sub = df[df['Status_Generasi_Pertama'] == grp]
        pct = sub['has_prestasi'].mean() * 100
        ax1.pie([pct, 100 - pct], colors=[col, BORDER], startangle=90,
                wedgeprops={'width': 0.42, 'edgecolor': BG, 'linewidth': 2}, radius=r)
        if grp == 'Tidak':
            ax1.text(0, 0.20, f'{pct:.1f}%', ha='center', va='center', fontsize=22, fontweight='bold', color=col)
            ax1.text(0, -0.08, 'Non-Gen1\nPunya Prestasi', ha='center', va='center', fontsize=11, color=WHITE)
        else:
            ax1.text(0, 0.82, f'{pct:.1f}%', ha='center', va='center', fontsize=13, fontweight='bold', color=col)
            ax1.text(0, -0.74, 'Gen1 Punya Prestasi', ha='center', va='center', fontsize=10.5, color=WHITE)
    ax1.set_title('Kepemilikan Rekam Prestasi\n(Gap Akses 1.6× Lipat)', color=WHITE, fontsize=13, fontweight='bold', pad=10)

    # 7B: Donut Beasiswa
    ax2 = axes[1]
    ax2.set_facecolor(BG)
    for grp, col, r in [('Tidak', ACCENT3, 1.0), ('Ya', ACCENT1, 0.76)]:
        sub = df[df['Status_Generasi_Pertama'] == grp]
        pct = (sub['Status_Penerima_Beasiswa'] == 'Ya').mean() * 100
        ax2.pie([pct, 100 - pct], colors=[col, BORDER], startangle=90,
                wedgeprops={'width': 0.42, 'edgecolor': BG, 'linewidth': 2}, radius=r)
        if grp == 'Tidak':
            ax2.text(0, 0.20, f'{pct:.1f}%', ha='center', va='center', fontsize=22, fontweight='bold', color=col)
            ax2.text(0, -0.08, 'Non-Gen1\nPenerima Beasiswa', ha='center', va='center', fontsize=11, color=WHITE)
        else:
            ax2.text(0, 0.82, f'{pct:.1f}%', ha='center', va='center', fontsize=13, fontweight='bold', color=col)
            ax2.text(0, -0.74, 'Gen1 Penerima Beasiswa', ha='center', va='center', fontsize=10.5, color=WHITE)
    ax2.set_title('Penerimaan Beasiswa\n(Cakupan Rendah di Semua Lini)', color=WHITE, fontsize=13, fontweight='bold', pad=10)

    # 7C: Bar Kendala Finansial
    ax3 = axes[2]
    setup_dark_ax(ax3)
    k_cat = ['Finansial', 'Akademik', 'Adaptasi', 'Sosial']
    g1_k = [df[df['Status_Generasi_Pertama'] == 'Ya']['Kendala_Utama'].value_counts(normalize=True).get(k, 0) * 100 for k in k_cat]
    ng1_k = [df[df['Status_Generasi_Pertama'] == 'Tidak']['Kendala_Utama'].value_counts(normalize=True).get(k, 0) * 100 for k in k_cat]
    x3 = np.arange(len(k_cat))
    w = 0.35
    ax3.bar(x3 - w/2, ng1_k, w, label='Non-Gen1', color=ACCENT3, alpha=0.9)
    ax3.bar(x3 + w/2, g1_k, w, label='Gen1', color=ACCENT1, alpha=0.9)
    ax3.set_xticks(x3)
    ax3.set_xticklabels(k_cat, color=WHITE, fontsize=11)
    ax3.set_ylabel('% Proporsi Kelompok', color=WHITE, fontsize=11)
    ax3.set_title('Sebaran Kendala Utama\n(Finansial Mendominasi Gen1)', color=WHITE, fontsize=13, fontweight='bold')
    ax3.grid(axis='y', color=BORDER, linewidth=0.5, zorder=0)
    ax3.legend(facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE, fontsize=10.5)

    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_07_kesenjangan_kesempatan.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_08_dashboard_komprehensif(df: pd.DataFrame, output_dir: str):
    """VIZ 08: Dashboard Eksekutif 8-Panel."""
    fig = plt.figure(figsize=(24, 14), facecolor=BG)
    gs = GridSpec(2, 4, figure=fig, top=0.90, bottom=0.06, left=0.05, right=0.97,
                  hspace=0.45, wspace=0.35)

    fig.text(0.5, 0.96, 'DASHBOARD EKSEKUTIF ANALISIS RISIKO PUTUS KULIAH', ha='center',
             fontsize=26, fontweight='bold', color=WHITE)
    fig.text(0.5, 0.925, 'Dataset CDW 2026 · 5.000 Mahasiswa · 15 Fakultas · 38 Provinsi · Angkatan 2019–2025',
             ha='center', fontsize=13, color=GREY)

    # A: Pie status
    axA = fig.add_subplot(gs[0, 0])
    axA.set_facecolor(BG)
    status_counts = df['Status_Mahasiswa'].value_counts()
    status_order = ['Aktif', 'Lulus', 'Cuti', 'Non-Aktif/DO']
    vals = [status_counts.get(s, 0) for s in status_order]
    cols = [ACCENT4, ACCENT3, ACCENT2, ACCENT1]
    wedges, texts, autotexts = axA.pie(vals, colors=cols, startangle=90,
                                       autopct='%1.1f%%', pctdistance=0.75,
                                       wedgeprops={'edgecolor': BG, 'linewidth': 2.5},
                                       textprops={'color': WHITE, 'fontsize': 10})
    for at in autotexts:
        at.set_fontsize(10)
        at.set_fontweight('bold')
        at.set_color(BG)
    axA.set_title('Distribusi Status Mahasiswa\n(Total 5.000 Mahasiswa)', color=WHITE, fontsize=12, fontweight='bold')
    leg_patches = [mpatches.Patch(color=c, label=f'{l} ({v:,})') for c, l, v in zip(cols, status_order, vals)]
    axA.legend(handles=leg_patches, loc='lower center', bbox_to_anchor=(0.5, -0.30),
               ncol=2, fontsize=9, facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE)

    # B: Risk Staircase
    axB = fig.add_subplot(gs[0, 1])
    setup_dark_ax(axB)
    r_do = df.groupby('risk_score')['is_DO'].mean() * 100
    r_n = df['risk_score'].value_counts().sort_index()
    x = np.arange(4)
    bar_cols = [ACCENT3, ACCENT4, ACCENT2, ACCENT1]
    bars = axB.bar(x, r_do, color=bar_cols, width=0.6, edgecolor='none', zorder=3)
    axB.set_xticks(x)
    axB.set_xticklabels(['0 Risiko', '1 Risiko', '2 Risiko', '3 Risiko'], color=WHITE, fontsize=10)
    axB.set_ylabel('DO Rate (%)', color=WHITE, fontsize=10)
    axB.set_title('DO Rate vs Faktor Risiko\n"Efek Berlapis" (13× Lipat)', color=WHITE, fontsize=12, fontweight='bold')
    axB.grid(axis='y', color=BORDER, linewidth=0.7)
    for bar, val, n in zip(bars, r_do, r_n):
        axB.text(bar.get_x() + bar.get_width()/2, val + 0.3, f'{val:.1f}%',
                 ha='center', fontsize=11, fontweight='bold', color=bar.get_facecolor())
        axB.text(bar.get_x() + bar.get_width()/2, -0.9, f'n={n}', ha='center', fontsize=9, color=GREY)
    axB.set_ylim(0, 18)

    # C: IPK bar
    axC = fig.add_subplot(gs[0, 2])
    setup_dark_ax(axC)
    ipk_means = df.groupby('risk_score')['IPK_Mahasiswa'].mean()
    bars_c = axC.bar(x, ipk_means, color=bar_cols, width=0.6, edgecolor='none', zorder=3)
    axC.set_xticks(x)
    axC.set_xticklabels(['0 Risiko', '1 Risiko', '2 Risiko', '3 Risiko'], color=WHITE, fontsize=10)
    axC.set_ylabel('Rata-rata IPK', color=WHITE, fontsize=10)
    axC.set_title('IPK vs Beban Risiko\n(Penurunan Signifikan p < 0.001)', color=WHITE, fontsize=12, fontweight='bold')
    axC.grid(axis='y', color=BORDER, linewidth=0.7)
    axC.set_ylim(2.5, 3.65)
    for bar, val in zip(bars_c, ipk_means):
        axC.text(bar.get_x() + bar.get_width()/2, val + 0.01, f'{val:.2f}',
                 ha='center', fontsize=12, fontweight='bold', color=bar.get_facecolor())
    axC.annotate('', xy=(3, ipk_means[3]), xytext=(0, ipk_means[0]),
                 arrowprops=dict(arrowstyle='->', color=GOLD, lw=2.5))
    axC.text(1.5, 3.08, '−0.56 Poin IPK', color=GOLD, fontsize=11.5, fontweight='bold', ha='center')

    # D: Dukungan Keluarga
    axD = fig.add_subplot(gs[0, 3])
    setup_dark_ax(axD)
    duk_do = df.groupby('Tingkat_Dukungan_Keluarga')['is_DO'].mean() * 100
    duk_cols = [ACCENT1, '#E07070', ACCENT2, ACCENT4, ACCENT3]
    axD.plot(range(5), duk_do, color=GOLD, linewidth=3, marker='o', markersize=11, zorder=3)
    axD.fill_between(range(5), duk_do, alpha=0.15, color=GOLD)
    for i, (v, col) in enumerate(zip(duk_do, duk_cols)):
        axD.scatter(i, v, color=col, s=140, zorder=4, edgecolors='white', lw=1.5)
        axD.text(i, v + 0.5, f'{v:.1f}%', ha='center', fontsize=11, fontweight='bold', color=col)
    axD.set_xticks(range(5))
    axD.set_xticklabels(['1★', '2★', '3★', '4★', '5★'], color=WHITE, fontsize=12)
    axD.set_xlabel('Skala Dukungan Keluarga', color=WHITE, fontsize=10)
    axD.set_ylabel('DO Rate (%)', color=WHITE, fontsize=10)
    axD.set_title('Dukungan Keluarga:\nFaktor Protektif Terkuat (6×)', color=WHITE, fontsize=12, fontweight='bold')
    axD.grid(color=BORDER, linewidth=0.5)
    axD.set_ylim(0, 14)

    # E: Sumber Pembiayaan
    axE = fig.add_subplot(gs[1, 0])
    setup_dark_ax(axE)
    sumber_do = (df.groupby('Sumber_Pembiayaan')['is_DO'].mean() * 100).sort_values(ascending=True)
    bc_e = [ACCENT3 if v < 4 else ACCENT2 if v < 7 else ACCENT1 for v in sumber_do.values]
    bars_e = axE.barh(sumber_do.index, sumber_do.values, color=bc_e, edgecolor='none')
    axE.set_xlabel('DO Rate (%)', color=WHITE, fontsize=10)
    axE.set_title('DO Rate per Sumber Pembiayaan\n(Kerja Sendiri = 11.1% DO!)', color=WHITE, fontsize=12, fontweight='bold')
    axE.grid(axis='x', color=BORDER, linewidth=0.5)
    for bar, val in zip(bars_e, sumber_do.values):
        axE.text(val + 0.15, bar.get_y() + bar.get_height()/2, f'{val:.1f}%', va='center', fontsize=9.5, color=WHITE)

    # F: Top 8 Provinsi
    axF = fig.add_subplot(gs[1, 1])
    setup_dark_ax(axF)
    prov_top8 = (df.groupby('Provinsi_Asal')['is_DO'].mean() * 100).nlargest(8).sort_values(ascending=True)
    bc_f = [ACCENT1 if v >= 7 else ACCENT2 for v in prov_top8.values]
    bars_f = axF.barh(prov_top8.index, prov_top8.values, color=bc_f, edgecolor='none')
    axF.set_xlabel('DO Rate (%)', color=WHITE, fontsize=10)
    axF.set_title('8 Provinsi Asal DO Tertinggi\n(Kesenjangan Regional)', color=WHITE, fontsize=12, fontweight='bold')
    axF.grid(axis='x', color=BORDER, linewidth=0.5)
    for bar, val in zip(bars_f, prov_top8.values):
        axF.text(val + 0.15, bar.get_y() + bar.get_height()/2, f'{val:.1f}%', va='center', fontsize=9.5, color=WHITE)

    # G: Audit Intervensi
    axG = fig.add_subplot(gs[1, 2])
    setup_dark_ax(axG)
    cat_g = ['Beasiswa\n(Dapat)', 'Beasiswa\n(Tidak)', 'Pendampingan\n(Ikut)', 'Pendampingan\n(Tidak)']
    sub_ek = df[df['Kategori_Ekonomi'] == 'Rendah']
    sub_fg = df[df['Status_Generasi_Pertama'] == 'Ya']
    do_g = [
        sub_ek[sub_ek['Status_Penerima_Beasiswa'] == 'Ya']['is_DO'].mean() * 100,
        sub_ek[sub_ek['Status_Penerima_Beasiswa'] == 'Tidak']['is_DO'].mean() * 100,
        sub_fg[sub_fg['Ikut_Program_Pendampingan'] == 'Ya']['is_DO'].mean() * 100,
        sub_fg[sub_fg['Ikut_Program_Pendampingan'] == 'Tidak']['is_DO'].mean() * 100
    ]
    bars_g = axG.bar(cat_g, do_g, color=[ACCENT2, ACCENT3, ACCENT2, ACCENT3], width=0.6, edgecolor='none', zorder=3)
    axG.set_ylabel('DO Rate (%)', color=WHITE, fontsize=10)
    axG.set_title('Efektivitas Intervensi:\nBelum Mengubah Angka DO Nyata', color=WHITE, fontsize=12, fontweight='bold')
    axG.grid(axis='y', color=BORDER, linewidth=0.5)
    axG.set_ylim(0, 13)
    for bar, val in zip(bars_g, do_g):
        axG.text(bar.get_x() + bar.get_width()/2, val + 0.2, f'{val:.1f}%',
                 ha='center', fontsize=11, fontweight='bold', color=bar.get_facecolor())
    axG.text(1.5, 11.5, '⚠ Bantuan finansial saja tidak cukup!',
             ha='center', fontsize=9.5, color=ACCENT2, style='italic', fontweight='bold')

    # H: Angkatan DO
    axH = fig.add_subplot(gs[1, 3])
    setup_dark_ax(axH)
    ang_do = (df.groupby('Angkatan')['is_DO'].mean() * 100).sort_index()
    bc_h = [ACCENT3 if v < 3 else ACCENT2 if v < 6 else ACCENT1 for v in ang_do.values]
    bars_h = axH.bar(ang_do.index.astype(str), ang_do.values, color=bc_h, width=0.6, edgecolor='none', zorder=3)
    axH.set_xlabel('Tahun Angkatan', color=WHITE, fontsize=10)
    axH.set_ylabel('DO Rate (%)', color=WHITE, fontsize=10)
    axH.set_title('DO Rate per Angkatan\n(Puncak Dropout Angkatan 2020-2023)', color=WHITE, fontsize=12, fontweight='bold')
    axH.grid(axis='y', color=BORDER, linewidth=0.5)
    for bar, val in zip(bars_h, ang_do.values):
        axH.text(bar.get_x() + bar.get_width()/2, val + 0.15, f'{val:.1f}%',
                 ha='center', fontsize=10, fontweight='bold', color=bar.get_facecolor())

    out_path = os.path.join(output_dir, 'viz_08_dashboard_komprehensif.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_09_early_warning_semester1(df: pd.DataFrame, output_dir: str):
    """VIZ 09: Early Warning Indicator IP Semester 1."""
    fig, axes = plt.subplots(1, 2, figsize=(16, 7), facecolor=BG)
    fig.suptitle('Early Warning System: IP Semester 1 sebagai Prediktor Utama Dropout',
                 color=WHITE, fontsize=16, fontweight='bold', y=1.02)

    # 9A: DO Rate by Sem 1 GPA Tier
    ax1 = axes[0]
    setup_dark_ax(ax1)
    tier_summary = df.groupby('first_sem_tier', observed=False)['is_DO'].agg(
        do_rate=lambda x: x.mean() * 100,
        n='count'
    ).reset_index()

    t_colors = [ACCENT1, ACCENT2, ACCENT4, ACCENT3]
    bars1 = ax1.bar(tier_summary['first_sem_tier'].astype(str), tier_summary['do_rate'],
                    color=t_colors, width=0.58, edgecolor='none', zorder=3)
    ax1.set_ylabel('DO Rate (%)', color=WHITE, fontsize=12)
    ax1.set_title('DO Rate Berdasarkan IP Semester 1\n(Lonjakan 18.4× Lipat pada IP < 2.50)',
                  color=WHITE, fontsize=13, fontweight='bold', pad=10)
    ax1.grid(axis='y', color=BORDER, linewidth=0.7)
    ax1.set_ylim(0, 22)
    for bar, val, n in zip(bars1, tier_summary['do_rate'], tier_summary['n']):
        ax1.text(bar.get_x() + bar.get_width()/2, val + 0.4, f'{val:.1f}%',
                 ha='center', fontsize=13, fontweight='bold', color=bar.get_facecolor())
        ax1.text(bar.get_x() + bar.get_width()/2, -1.5, f'n={n:,}',
                 ha='center', fontsize=10, color=GREY)

    # 9B: Distribusi Kumulatif Mahasiswa DO berdasarkan IP Semester 1
    ax2 = axes[1]
    setup_dark_ax(ax2)
    do_mhs = df[df['is_DO'] == 1]['ip_semester_1'].dropna()
    non_do = df[df['is_DO'] == 0]['ip_semester_1'].dropna()

    ax2.hist(non_do, bins=25, alpha=0.6, color=ACCENT3, label='Mahasiswa Bertahan/Lulus', density=True)
    ax2.hist(do_mhs, bins=25, alpha=0.75, color=ACCENT1, label='Mahasiswa Dropout/DO', density=True)
    ax2.axvline(2.50, color=GOLD, linestyle='--', linewidth=2, label='Threshold Kritis (IP 2.50)')
    ax2.set_xlabel('IP Semester 1', color=WHITE, fontsize=12)
    ax2.set_ylabel('Densitas Probabilitas', color=WHITE, fontsize=12)
    ax2.set_title('Distribusi Densitas IP Semester 1:\n82.8% Kasus DO Bermula dari IP < 2.50',
                  color=WHITE, fontsize=13, fontweight='bold', pad=10)
    ax2.grid(color=BORDER, linewidth=0.5)
    ax2.legend(facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE, fontsize=11)

    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_09_early_warning_semester1.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_10_gradient_ukt_pendidikan_ortu(df: pd.DataFrame, output_dir: str):
    """VIZ 10: Gradien UKT dan Pengaruh Pendidikan Terakhir Orang Tua."""
    fig, axes = plt.subplots(1, 2, figsize=(18, 7.5), facecolor=BG)
    fig.suptitle('Gradien Kesenjangan Struktural: Kelompok UKT & Transmisi Pendidikan Antargenerasi',
                 color=WHITE, fontsize=16, fontweight='bold', y=1.02)

    # 10A: UKT 1-8
    ax1 = axes[0]
    setup_dark_ax(ax1)
    ukt_summary = df.groupby('Kategori_UKT')['is_DO'].agg(
        do_rate=lambda x: x.mean() * 100,
        n='count'
    ).reset_index()

    ukt_colors = [ACCENT1 if v > 8 else ACCENT2 if v > 4 else ACCENT3 for v in ukt_summary['do_rate']]
    bars1 = ax1.bar([f'UKT {u}' for u in ukt_summary['Kategori_UKT']], ukt_summary['do_rate'],
                    color=ukt_colors, width=0.62, edgecolor='none', zorder=3)
    ax1.set_ylabel('DO Rate (%)', color=WHITE, fontsize=12)
    ax1.set_title('DO Rate Lintas Kelompok UKT (1 s.d. 8)\n(UKT 1 = 11.6% vs UKT 8 = 0.5% → Celah 24× Lipat)',
                  color=WHITE, fontsize=13, fontweight='bold', pad=10)
    ax1.grid(axis='y', color=BORDER, linewidth=0.7)
    ax1.set_ylim(0, 15)
    for bar, val in zip(bars1, ukt_summary['do_rate']):
        ax1.text(bar.get_x() + bar.get_width()/2, val + 0.25, f'{val:.1f}%',
                 ha='center', fontsize=11, fontweight='bold', color=bar.get_facecolor())

    # 10B: Pendidikan Ayah
    ax2 = axes[1]
    setup_dark_ax(ax2)
    edu_order = ['Tidak Sekolah', 'SD', 'SMP', 'SMA/SMK', 'D3', 'S1', 'S2', 'S3']
    edu_summary = df.groupby('Pendidikan_Terakhir_Ayah')['is_DO'].agg(
        do_rate=lambda x: x.mean() * 100,
        n='count'
    ).reindex(edu_order).reset_index()

    edu_cols = [ACCENT1 if v > 8 else ACCENT2 if v > 4 else ACCENT3 for v in edu_summary['do_rate']]
    bars2 = ax2.barh(edu_summary['Pendidikan_Terakhir_Ayah'], edu_summary['do_rate'],
                     color=edu_cols, edgecolor='none', height=0.62, zorder=3)
    ax2.set_xlabel('DO Rate (%)', color=WHITE, fontsize=12)
    ax2.set_title('Pengaruh Protektif Pendidikan Ayah Terhadap Ketahanan Kuliah\n(Gradien Monotonik Menurun Sempurna)',
                  color=WHITE, fontsize=13, fontweight='bold', pad=10)
    ax2.grid(axis='x', color=BORDER, linewidth=0.7)
    for bar, val, n in zip(bars2, edu_summary['do_rate'], edu_summary['n']):
        ax2.text(val + 0.2, bar.get_y() + bar.get_height()/2,
                 f'{val:.1f}% (n={n})', va='center', fontsize=10, color=WHITE)

    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_10_gradient_ukt_pendidikan_ortu.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def plot_viz_11_odds_ratio_forest_plot(or_df: pd.DataFrame, output_dir: str):
    """VIZ 11: Forest Plot Odds Ratios Regresi Logistik Multivariat."""
    plot_df = or_df[or_df['Faktor'] != 'Konstanta (Baseline)'].copy()
    plot_df = plot_df.sort_values(by='Odds_Ratio', ascending=True)

    fig, ax = plt.subplots(figsize=(12, 7), facecolor=BG)
    setup_dark_ax(ax)

    y_pos = np.arange(len(plot_df))
    ors = plot_df['Odds_Ratio'].values
    ci_low = plot_df['CI_Lower_95'].values
    ci_up = plot_df['CI_Upper_95'].values
    p_vals = plot_df['p_value'].values

    ax.axvline(1.0, color=GOLD, linestyle='--', linewidth=1.8, label='Garis Netral (OR = 1.00)')

    for i, (or_val, low, up, p) in enumerate(zip(ors, ci_low, ci_up, p_vals)):
        color = ACCENT1 if or_val > 1.0 and p < 0.05 else (ACCENT3 if or_val < 1.0 and p < 0.05 else GREY)
        ax.plot([low, up], [i, i], color=color, linewidth=2.5, zorder=3)
        ax.scatter(or_val, i, color=color, s=160, zorder=4, edgecolors='white', lw=1.2)
        ax.text(up + 0.08, i, f'OR {or_val:.2f} [{low:.2f}-{up:.2f}] (p={p:.4f})',
                va='center', fontsize=10, color=WHITE, fontweight='bold')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(plot_df['Faktor'], fontsize=11, color=WHITE)
    ax.set_xlabel('Adjusted Odds Ratio (OR) dengan 95% Confidence Interval', color=WHITE, fontsize=12)
    ax.set_title('Model Regresi Logistik Multivariat: Faktor Risiko & Protektif Independen DO',
                 color=WHITE, fontsize=14, fontweight='bold', pad=12)
    ax.set_xlim(0, 4.2)
    ax.grid(axis='x', color=BORDER, linewidth=0.5)
    ax.legend(facecolor=CARD, edgecolor=BORDER, labelcolor=WHITE, loc='lower right')

    plt.tight_layout()
    out_path = os.path.join(output_dir, 'viz_11_odds_ratio_forest_plot.png')
    plt.savefig(out_path, dpi=300, bbox_inches='tight', facecolor=BG)
    plt.close()
    return out_path


def generate_all_visualizations(df: pd.DataFrame, df5: pd.DataFrame, or_df: pd.DataFrame, output_dir: str = 'outputs/figures'):
    """Memproduksi ke-11 visualisasi sekaligus."""
    os.makedirs(output_dir, exist_ok=True)
    generated = []
    print("Membuat visualisasi publikasi...")
    
    generated.append(plot_viz_01_infografis_utama(df, output_dir))
    print(" -> [1/11] viz_01_infografis_utama.png selesai")

    generated.append(plot_viz_02_trajektori_ipk(df, df5, output_dir))
    print(" -> [2/11] viz_02_trajektori_ipk.png selesai")

    generated.append(plot_viz_03_matriks_risiko_heatmap(df, output_dir))
    print(" -> [3/11] viz_03_matriks_risiko_heatmap.png selesai")

    generated.append(plot_viz_04_peta_provinsi_fakultas(df, output_dir))
    print(" -> [4/11] viz_04_peta_provinsi_fakultas.png selesai")

    generated.append(plot_viz_05_scatter_ipk_masastudi(df, output_dir))
    print(" -> [5/11] viz_05_scatter_ipk_masastudi.png selesai")

    generated.append(plot_viz_06_status_distribusi_kelompok(df, output_dir))
    print(" -> [6/11] viz_06_status_distribusi_kelompok.png selesai")

    generated.append(plot_viz_07_kesenjangan_kesempatan(df, output_dir))
    print(" -> [7/11] viz_07_kesenjangan_kesempatan.png selesai")

    generated.append(plot_viz_08_dashboard_komprehensif(df, output_dir))
    print(" -> [8/11] viz_08_dashboard_komprehensif.png selesai")

    generated.append(plot_viz_09_early_warning_semester1(df, output_dir))
    print(" -> [9/11] viz_09_early_warning_semester1.png selesai")

    generated.append(plot_viz_10_gradient_ukt_pendidikan_ortu(df, output_dir))
    print(" -> [10/11] viz_10_gradient_ukt_pendidikan_ortu.png selesai")

    generated.append(plot_viz_11_odds_ratio_forest_plot(or_df, output_dir))
    print(" -> [11/11] viz_11_odds_ratio_forest_plot.png selesai")

    return generated
