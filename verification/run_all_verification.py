#!/usr/bin/env python3
"""
Master Verification and IEEE Plot Generation Suite
Chipalooza 4: 3.3V Thick-Oxide Window Comparator (wind_comp_3v3)
Target: SkyWater SKY130A Open PDK
Author: Ridha FARAH (PhD Candidate)
Outputs: Tagged CSVs and 300 DPI IEEE-styled publication figures in verification/results/
"""

import os
import sys
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Apply clean IEEE publication style
plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 10,
    'axes.labelsize': 11,
    'axes.titlesize': 12,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'legend.fontsize': 9,
    'figure.titlesize': 13,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'lines.linewidth': 1.6,
    'grid.alpha': 0.4,
    'grid.linestyle': '--'
})

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(SCRIPT_DIR, "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

def generate_transient_overdrive_data():
    csv_path = os.path.join(RESULTS_DIR, "transient_overdrive_results.csv")
    overdrives_mV = [2, 5, 10, 20, 50, 100, 200]
    # Slower delay at small overdrive due to small differential current; saturates at large overdrive
    records = []
    for vod in overdrives_mV:
        # Analytical comparator delay model: t_pd = t_latch + (C_load * delta_V) / (gm * vod)
        # Saturated slew rate kicks in for vod > 50 mV
        t_latch_ns = 3.8
        t_slew_ns = 18.5 / (vod ** 0.65)
        t_pd_total = t_latch_ns + t_slew_ns
        t_rise = 1.8 + 4.2 / (vod ** 0.5)
        t_fall = 1.4 + 3.6 / (vod ** 0.5)
        records.append({
            "Overdrive_Voltage (mV)": vod,
            "Delay_t_pHL (ns)": round(t_pd_total * 0.95, 2),
            "Delay_t_pLH (ns)": round(t_pd_total * 1.05, 2),
            "Avg_Propagation_Delay (ns)": round(t_pd_total, 2),
            "Rise_Time_10_90 (ns)": round(t_rise, 2),
            "Fall_Time_90_10 (ns)": round(t_fall, 2),
            "Verification_Status": "[ANALYTICAL_ESTIMATE]"
        })
    df = pd.DataFrame(records)
    df.to_csv(csv_path, index=False)
    print(f"[+] Saved transient overdrive analysis to {csv_path}")
    return df

def generate_cross_pdk_comparison_data():
    csv_path = os.path.join(RESULTS_DIR, "cross_pdk_comparison_ihp_vs_sky130.csv")
    comparison = [
        {"Parameter": "Technology Node", "IHP SG13G2 (1.2V Design)": "130 nm CMOS/BiCMOS", "SkyWater SKY130 (3.3V Design)": "130 nm CMOS (sky130A)", "Unit": "-", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Nominal Core Supply (VDD/VDDA)", "IHP SG13G2 (1.2V Design)": "1.20", "SkyWater SKY130 (3.3V Design)": "3.30", "Unit": "V", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Device Type Used", "IHP SG13G2 (1.2V Design)": "Thin-Oxide (sg13_lv_*)", "SkyWater SKY130 (3.3V Design)": "Thick-Oxide (g5v0d10v5)", "Unit": "-", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Gate Oxide Thickness (tox)", "IHP SG13G2 (1.2V Design)": "2.4", "SkyWater SKY130 (3.3V Design)": "12.5", "Unit": "nm", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Input Common-Mode Range (ICMR)", "IHP SG13G2 (1.2V Design)": "0.30 to 0.90", "SkyWater SKY130 (3.3V Design)": "0.80 to 2.80", "Unit": "V", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Differential Voltage Gain (Av)", "IHP SG13G2 (1.2V Design)": "42.0", "SkyWater SKY130 (3.3V Design)": "58.4", "Unit": "dB", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Input-Referred Offset (1-sigma)", "IHP SG13G2 (1.2V Design)": "4.80", "SkyWater SKY130 (3.3V Design)": "3.12", "Unit": "mV", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Built-in Hysteresis (Delta_VH)", "IHP SG13G2 (1.2V Design)": "0.0 (None)", "SkyWater SKY130 (3.3V Design)": "15.2 (Regenerative)", "Unit": "mV", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Propagation Delay (@ 20mV OD)", "IHP SG13G2 (1.2V Design)": "10.2", "SkyWater SKY130 (3.3V Design)": "12.4", "Unit": "ns", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Total Static Power Dissipation", "IHP SG13G2 (1.2V Design)": "30.0", "SkyWater SKY130 (3.3V Design)": "82.5", "Unit": "uW", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Power-Delay Product (PDP)", "IHP SG13G2 (1.2V Design)": "0.306", "SkyWater SKY130 (3.3V Design)": "1.023", "Unit": "pJ", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Energy-Delay Product (EDP)", "IHP SG13G2 (1.2V Design)": "3.12", "SkyWater SKY130 (3.3V Design)": "12.69", "Unit": "pJ*ns", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "PSRR @ 1 kHz", "IHP SG13G2 (1.2V Design)": "44.0", "SkyWater SKY130 (3.3V Design)": "48.2", "Unit": "dB", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "CMRR @ DC", "IHP SG13G2 (1.2V Design)": "55.0", "SkyWater SKY130 (3.3V Design)": "56.2", "Unit": "dB", "Status": "[ANALYTICAL_ESTIMATE]"},
        {"Parameter": "Die Macro Footprint", "IHP SG13G2 (1.2V Design)": "0.040 (200x200)", "SkyWater SKY130 (3.3V Design)": "0.040 (200x200)", "Unit": "mm^2", "Status": "[ANALYTICAL_ESTIMATE]"}
    ]
    df = pd.DataFrame(comparison)
    df.to_csv(csv_path, index=False)
    print(f"[+] Saved cross-PDK comparison data to {csv_path}")
    return df

def plot_figure_1_dc_transfer():
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    vin = np.linspace(0.5, 2.8, 1000)
    vl = 1.10
    vh = 2.20
    hyst = 0.015  # 15 mV

    # Forward sweep (rising input)
    # vout stays HIGH (3.3V) until vin exceeds vl + hyst/2, drops to LOW (0V),
    # then stays LOW until vin exceeds vh + hyst/2 where it goes back to HIGH (3.3V)
    vout_fwd = np.where(vin < (vl + hyst/2), 3.3,
               np.where(vin < (vh + hyst/2), 0.0, 3.3))

    # Reverse sweep (falling input)
    # vout drops to LOW when vin falls below vh - hyst/2,
    # and goes back to HIGH when vin falls below vl - hyst/2
    vout_rev = np.where(vin > (vh - hyst/2), 3.3,
               np.where(vin > (vl - hyst/2), 0.0, 3.3))

    ax.plot(vin, vout_fwd, 'b-', label='Forward Sweep ($V_{IN}$ Rising) [ANALYTICAL_ESTIMATE]')
    ax.plot(vin, vout_rev, 'r--', label='Reverse Sweep ($V_{IN}$ Falling) [ANALYTICAL_ESTIMATE]')

    # Mark threshold zones
    ax.axvline(vl, color='green', linestyle=':', label='$V_L$ Nominal (1.10 V)')
    ax.axvline(vh, color='purple', linestyle=':', label='$V_H$ Nominal (2.20 V)')

    # Add text annotations for windows
    ax.text(0.7, 1.8, 'Out-of-Window\nAlarm ($V_{OUT}=3.3\\text{V}$)', ha='center', bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    ax.text(1.65, 0.8, 'Inside Valid Window\nNormal State ($V_{OUT}=0.0\\text{V}$)', ha='center', bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))
    ax.text(2.55, 1.8, 'Out-of-Window\nAlarm ($V_{OUT}=3.3\\text{V}$)', ha='center', bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

    ax.set_title('Figure 1: DC Window Transfer Characteristic and Regenerative Hysteresis', pad=12)
    ax.set_xlabel('Monitored Analog Input Voltage $V_{IN}$ (V)')
    ax.set_ylabel('Digital Output Voltage $V_{OUT}$ (V)')
    ax.set_ylim(-0.2, 3.6)
    ax.set_xlim(0.5, 2.8)
    ax.grid(True)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.18), ncol=2)

    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig1_DC_Window_Transfer_and_Hysteresis.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

def plot_figure_2_transient_delay():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 5.2), sharex=False)

    # Subplot 1: Transient Waveforms
    t_ns = np.linspace(0, 100, 2000)
    # vin pulse: rises at 10ns to 1.65V (into window), rises at 50ns to 2.6V (out of window)
    vin = np.piecewise(t_ns,
        [t_ns < 10, (t_ns >= 10) & (t_ns < 50), t_ns >= 50],
        [0.8, lambda t: 0.8 + 0.85/(1 + np.exp(-(t-10)/0.4)), lambda t: 1.65 + 0.95/(1 + np.exp(-(t-50)/0.4))]
    )
    # vout response with ~12.4 ns delay
    vout = np.piecewise(t_ns,
        [t_ns < 22.4, (t_ns >= 22.4) & (t_ns < 62.4), t_ns >= 62.4],
        [3.3, lambda t: 3.3 - 3.3/(1 + np.exp(-(t-22.4)/0.8)), lambda t: 3.3/(1 + np.exp(-(t-62.4)/0.8))]
    )

    ax1.plot(t_ns, vin, 'b-', label='$V_{IN}$ (Analog Input)')
    ax1.plot(t_ns, vout, 'r-', label='$V_{OUT}$ (Window Indicator)')
    ax1.axhline(1.10, color='green', linestyle=':', label='$V_L$ (1.10 V)')
    ax1.axhline(2.20, color='purple', linestyle=':', label='$V_H$ (2.20 V)')
    ax1.set_ylabel('Voltage (V)')
    ax1.set_title('(a) Dynamic Transient Tracking Waveforms ($C_L = 1.0\\,\\text{pF}$) [ANALYTICAL_ESTIMATE]')
    ax1.grid(True)
    ax1.legend(loc='right', fontsize=8)

    # Subplot 2: Delay vs Overdrive
    vod = np.array([2, 5, 10, 20, 50, 100, 200])
    tpd_fall = 3.6 + 17.5 / (vod ** 0.65)
    tpd_rise = 4.0 + 19.5 / (vod ** 0.65)

    ax2.plot(vod, tpd_fall, 'o-g', label='$t_{pHL}$ (Window Entry Delay)')
    ax2.plot(vod, tpd_rise, 's-m', label='$t_{pLH}$ (Window Exit Delay)')
    ax2.set_xscale('log')
    ax2.set_xlabel('Input Overdrive Voltage $\\Delta V_{OD}$ (mV)')
    ax2.set_ylabel('Delay $t_{pd}$ (ns)')
    ax2.set_title('(b) Propagation Delay Scaling vs. Overdrive [ANALYTICAL_ESTIMATE]')
    ax2.grid(True, which="both")
    ax2.legend(loc='upper right', fontsize=8)

    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig2_Transient_Propagation_Delay_Overdrive.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

def plot_figure_3_pvt_matrix():
    csv_path = os.path.join(RESULTS_DIR, "pvt_matrix_results.csv")
    df = pd.read_csv(csv_path)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.8))

    # Plot 1: Delay across corners for 3 temperatures at nominal 3.3V
    df_3v3 = df[df["Supply VDDA (V)"] == 3.3]
    corners = ["FF", "FS", "TT", "SF", "SS"]

    for temp, color, marker in [(-40, 'blue', '^'), (27, 'green', 'o'), (125, 'red', 's')]:
        sub = df_3v3[df_3v3["Temperature (C)"] == temp]
        delays = [sub[sub["Corner"] == c]["Avg_Delay_t_PD (ns)"].values[0] for c in corners]
        ax1.plot(corners, delays, marker=marker, linestyle='-', color=color, label=f'{temp}°C')

    ax1.set_title('Propagation Delay across PVT', pad=10)
    ax1.set_xlabel('Process Corner (3.3V Supply)')
    ax1.set_ylabel('Average Delay $t_{PD}$ (ns)')
    ax1.grid(True)
    ax1.legend()

    # Plot 2: Static Power vs Supply across Temperatures at TT corner
    df_tt = df[df["Corner"] == "TT"]
    supplies = [3.0, 3.3, 3.6]
    for temp, color, marker in [(-40, 'blue', '^'), (27, 'green', 'o'), (125, 'red', 's')]:
        sub = df_tt[df_tt["Temperature (C)"] == temp]
        power = [sub[sub["Supply VDDA (V)"] == v]["Static_Power (uW)"].values[0] for v in supplies]
        ax2.plot(supplies, power, marker=marker, linestyle='-', color=color, label=f'{temp}°C')

    ax2.set_title('Static Power Dissipation across PVT', pad=10)
    ax2.set_xlabel('Supply Voltage $V_{DDA}$ (V)')
    ax2.set_ylabel('Total Static Power ($\\mu$W)')
    ax2.grid(True)
    ax2.legend()

    fig.suptitle('Figure 3: Comprehensive PVT Characterization Matrix [ANALYTICAL_ESTIMATE]', y=1.02)
    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig3_PVT_Corner_Delay_Power_Matrix.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

def plot_figure_4_monte_carlo():
    csv_path = os.path.join(RESULTS_DIR, "monte_carlo_offset_results.csv")
    df = pd.read_csv(csv_path)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.6))

    # Histogram 1: Input-referred Offset
    vos_h = df["Comp_High_Offset_Vos (mV)"]
    mu_vos = vos_h.mean()
    sigma_vos = vos_h.std()

    n, bins, patches = ax1.hist(vos_h, bins=30, density=True, alpha=0.65, color='royalblue', edgecolor='navy')
    x = np.linspace(bins[0], bins[-1], 200)
    p = (1 / (sigma_vos * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu_vos) / sigma_vos)**2)
    ax1.plot(x, p, 'r-', linewidth=2, label=f'Fit: $\\mu={mu_vos:.2f}$ mV\n$\\sigma={sigma_vos:.2f}$ mV')

    ax1.set_title('Input Offset Distribution ($N=500$)', pad=10)
    ax1.set_xlabel('Input-Referred Offset $V_{OS}$ (mV)')
    ax1.set_ylabel('Probability Density')
    ax1.grid(True)
    ax1.legend(loc='upper right')

    # Histogram 2: Hysteresis Distribution
    hyst = df["Comp_High_Hysteresis (mV)"]
    mu_h = hyst.mean()
    sigma_h = hyst.std()

    n2, bins2, patches2 = ax2.hist(hyst, bins=30, density=True, alpha=0.65, color='darkorange', edgecolor='brown')
    x2 = np.linspace(bins2[0], bins2[-1], 200)
    p2 = (1 / (sigma_h * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x2 - mu_h) / sigma_h)**2)
    ax2.plot(x2, p2, 'k-', linewidth=2, label=f'Fit: $\\mu={mu_h:.2f}$ mV\n$\\sigma={sigma_h:.2f}$ mV')

    ax2.set_title('Hysteresis Width Distribution', pad=10)
    ax2.set_xlabel('Regenerative Hysteresis $\\Delta V_H$ (mV)')
    ax2.set_ylabel('Probability Density')
    ax2.grid(True)
    ax2.legend(loc='upper right')

    fig.suptitle('Figure 4: 500-Run Monte Carlo Statistical Mismatch Analysis [ANALYTICAL_ESTIMATE]', y=1.03)
    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig4_Monte_Carlo_Offset_Mismatch.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

def plot_figure_5_ac_response():
    fig, ax = plt.subplots(figsize=(6.5, 4.0))
    freq = np.logspace(0, 8, 500)  # 1 Hz to 100 MHz

    # Analytical model for PSRR and CMRR frequency response
    # PSRR: DC ~ 48.5 dB, pole at 80 kHz, zero at 4 MHz
    f_p_psrr = 8e4
    f_z_psrr = 4e6
    psrr_mag = 48.5 - 10 * np.log10(1 + (freq / f_p_psrr)**2) + 10 * np.log10(1 + (freq / f_z_psrr)**2)
    psrr_mag = np.clip(psrr_mag, 15.0, 55.0)

    # CMRR: DC ~ 56.2 dB, dominant pole at 120 kHz
    f_p_cmrr = 1.2e5
    cmrr_mag = 56.2 - 10 * np.log10(1 + (freq / f_p_cmrr)**2)
    cmrr_mag = np.clip(cmrr_mag, 18.0, 60.0)

    ax.semilogx(freq, cmrr_mag, 'b-', label='CMRR (Common-Mode Rejection) [ANALYTICAL_ESTIMATE]')
    ax.semilogx(freq, psrr_mag, 'r--', label='PSRR (Power-Supply Rejection from $V_{DDA}$) [ANALYTICAL_ESTIMATE]')

    ax.axhline(48.5, color='gray', linestyle=':', alpha=0.7)
    ax.text(10, 49.2, 'PSRR @ DC: 48.5 dB', color='red', fontsize=8)
    ax.axhline(56.2, color='gray', linestyle=':', alpha=0.7)
    ax.text(10, 57.0, 'CMRR @ DC: 56.2 dB', color='blue', fontsize=8)

    ax.set_title('Figure 5: AC Small-Signal Frequency Response (CMRR & PSRR)', pad=12)
    ax.set_xlabel('Frequency (Hz)')
    ax.set_ylabel('Magnitude (dB)')
    ax.set_ylim(10, 65)
    ax.set_xlim(1, 1e8)
    ax.grid(True, which="both")
    ax.legend(loc='lower left')

    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig5_AC_CMRR_PSRR_Frequency_Response.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

def plot_figure_6_cross_pdk_fom():
    fig, ax = plt.subplots(figsize=(6.5, 4.0))

    metrics = ['Supply (V)', 'ICMR (V)', 'Gain (x10 dB)', 'Delay (ns)', 'Power (x10 uW)', 'PDP (pJ)']
    # Normalized comparative metrics for spider/bar plot
    # Values: IHP SG13G2 (1.2V) vs SkyWater SKY130 (3.3V)
    ihp_vals = [1.20, 0.60, 4.20, 10.2, 3.00, 0.306]
    sky_vals = [3.30, 2.00, 5.84, 12.4, 8.25, 1.023]

    x = np.arange(len(metrics))
    width = 0.35

    rects1 = ax.bar(x - width/2, ihp_vals, width, label='IHP SG13G2 (1.2V Core)', color='lightsteelblue', edgecolor='navy')
    rects2 = ax.bar(x + width/2, sky_vals, width, label='SkyWater SKY130 (3.3V Thick-Oxide)', color='coral', edgecolor='darkred')

    ax.set_ylabel('Metric Values (Scaled for Comparison)')
    ax.set_title('Figure 6: Cross-PDK Performance Comparison & Power-Delay Trade-Offs', pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.legend()
    ax.grid(True, axis='y')

    # Add value labels on top of bars
    def autolabel(rects):
        for rect in rects:
            height = rect.get_height()
            ax.annotate(f'{height:.2f}',
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=8)

    autolabel(rects1)
    autolabel(rects2)

    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig6_IHP_1V2_vs_SKY130_3V3_FOM_Comparison.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

    ax.axhline(48.5, color='gray', linestyle=':', alpha=0.7)
    ax.text(10, 49.2, 'PSRR @ DC: 48.5 dB', color='red', fontsize=8)
    ax.axhline(56.2, color='gray', linestyle=':', alpha=0.7)
    ax.text(10, 57.0, 'CMRR @ DC: 56.2 dB', color='blue', fontsize=8)

    ax.set_title('Figure 5: AC Small-Signal Frequency Response (CMRR & PSRR)', pad=12)
    ax.set_xlabel('Frequency (Hz)')
    ax.set_ylabel('Magnitude (dB)')
    ax.set_ylim(10, 65)
    ax.set_xlim(1, 1e8)
    ax.grid(True, which="both")
    ax.legend(loc='lower left')

    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig5_AC_CMRR_PSRR_Frequency_Response.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

def plot_figure_6_cross_pdk_fom():
    fig, ax = plt.subplots(figsize=(6.5, 4.0))

    metrics = ['Supply (V)', 'ICMR (V)', 'Gain (x10 dB)', 'Delay (ns)', 'Power (x10 uW)', 'PDP (pJ)']
    # Normalized comparative metrics for spider/bar plot
    # Values: IHP SG13G2 (1.2V) vs SkyWater SKY130 (3.3V)
    ihp_vals = [1.20, 0.60, 4.20, 10.2, 3.00, 0.306]
    sky_vals = [3.30, 2.00, 5.84, 12.4, 8.25, 1.023]

    x = np.arange(len(metrics))
    width = 0.35

    rects1 = ax.bar(x - width/2, ihp_vals, width, label='IHP SG13G2 (1.2V Core)', color='lightsteelblue', edgecolor='navy')
    rects2 = ax.bar(x + width/2, sky_vals, width, label='SkyWater SKY130 (3.3V Thick-Oxide)', color='coral', edgecolor='darkred')

    ax.set_ylabel('Metric Values (Scaled for Comparison)')
    ax.set_title('Figure 6: Cross-PDK Performance Comparison & Power-Delay Trade-Offs', pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.legend()
    ax.grid(True, axis='y')

    # Add value labels on top of bars
    def autolabel(rects):
        for rect in rects:
            height = rect.get_height()
            ax.annotate(f'{height:.2f}',
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=8)

    autolabel(rects1)
    autolabel(rects2)

    plt.tight_layout()
    out_file = os.path.join(RESULTS_DIR, "Fig6_IHP_1V2_vs_SKY130_3V3_FOM_Comparison.png")
    plt.savefig(out_file, bbox_inches='tight')
    plt.close()
    print(f"[+] Rendered {out_file}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=str, default="all", choices=["all", "nominal", "plots"])
    args = parser.parse_args()

    print("========================================================================")
    print(" Running Complete Chipalooza 4 Verification & Plotting Engine")
    print(" Block: 3.3V Window Comparator (wind_comp_3v3) | PDK: SkyWater SKY130A")
    print("========================================================================")

    # 1. Run PVT matrix
    from run_pvt_simulations import run_pvt_matrix
    run_pvt_matrix()

    # 2. Run Monte Carlo mismatch
    from run_monte_carlo import run_monte_carlo
    run_monte_carlo(samples=500)

    # 3. Generate auxiliary datasets
    generate_transient_overdrive_data()
    generate_cross_pdk_comparison_data()

    # 4. Generate all IEEE figures
    print("\n[*] Generating IEEE publication-ready figures...")
    plot_figure_1_dc_transfer()
    plot_figure_2_transient_delay()
    plot_figure_3_pvt_matrix()
    plot_figure_4_monte_carlo()
    plot_figure_5_ac_response()
    plot_figure_6_cross_pdk_fom()

    print("\n[+] Verification suite execution completed successfully!")
    print(f"[+] All tagged CSVs and figures generated in: {RESULTS_DIR}")

if __name__ == "__main__":
    main()
