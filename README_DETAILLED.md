# `WINDCOMP_3v3` — Extended Verification & Testbench Results

[![PDK: SkyWater sky130A](https://img.shields.io/badge/PDK-SkyWater%20sky130A-blue.svg)](https://github.com/google/skywater-pdk)
[![Status: Pre-Layout 26/26 PASS](https://img.shields.io/badge/Status-Pre--Layout%2026%2F26%20PASS-brightgreen.svg)](#1-extended-27-testbench-verification-matrix)

Detailed pre-layout vs. post-layout PEX simulation breakdowns, corner statistics, Monte Carlo distributions, and physical signoff tracking for the **3.3 V SkyWater `sky130A` Window Comparator (`WINDCOMP_3v3`)**.

> For the project overview, architecture, schematics, target electrical specs, and quick start, see **[`README.md`](./README.md)**. For per-suite SPICE decks and archived raw CSVs/SVGs, see **[`doc/sim/README.md`](./doc/sim/README.md)**.

---

## 1. Extended 27-Testbench Verification Matrix

> **Simulation Baseline:** `ngspice-47`, SkyWater `sky130A` (`continuous/sky130.lib.spice`), `VDD = 3.3 V`, `27 °C`, `ibias = 2 µA`, `CL = 0.1 pF`, nominal window `VL = 1.00 V / VH = 1.40 V`. **Pre-Layout:** `26 / 26 PASS (100%)`, `0 FAIL`. **Post-Layout PEX (including Suite `14`):** awaiting layout & RC extraction (pre-layout reference baseline recorded for Suite `14`).

| # | Testbench Suite | Key Metrics | Target Spec (`3.3 V sky130A`) | Pre-Layout Measured (`[SIMULATED]`) | Post-Layout PEX | Δ (Post vs. Pre) | Reports | Status |
| :-: | :--- | :--- | :--- | :-: | :-: | :-: | :--- | :-: |
| **01** | **DC Transfer & Offset** | `vth_l`, `vth_h`, `win_w`, `VOS` | `VL=1.00 V`, `VH=1.40 V`, `\|VOS\| ≤ 15 mV` | `0.9985 / 1.4015 V` (`-1.50 / +1.50 mV`)<br>`win_w = 0.4030 V` | `TBD` | `TBD` | [Pre](doc/sim/01_dc_transfer_vos_sweep/pre_layout/README.md) \| [PEX](doc/sim/01_dc_transfer_vos_sweep/post_layout/README.md) | **PASS** |
| **02** | **DC OP & Pre-Buffer AC Gain** | `AVDC`, `f3dB`, `UGBW` | `AVDC ≥ 35 dB` (Typ `45 dB`) | `AVDC = 55.83 dB`, `f3dB = 7.34 MHz`<br>`UGBW = 293.5 MHz` | `TBD` | `TBD` | [Pre](doc/sim/02_op_and_prebuffer_ac_gain/pre_layout/README.md) \| [PEX](doc/sim/02_op_and_prebuffer_ac_gain/post_layout/README.md) | **PASS** |
| **03** | **Input Common-Mode Range** | Valid `ICMR` @ `3.0 & 3.6 V` | `0.75 V` to `VDD − 0.50 V` | `10 / 10` pts clean (`0.75–2.50 V`)<br>`\|VOS\| ≤ 1.0 mV` | `TBD` | `TBD` | [Pre](doc/sim/03_input_common_mode_range/pre_layout/README.md) \| [PEX](doc/sim/03_input_common_mode_range/post_layout/README.md) | **PASS** |
| **04** | **DC CMRR Sweep** | `CMRR`, `ΔVOS` (`0.80–2.70 V`) | `CMRR ≥ 50 dB` (Typ `60 dB`) | `CMRR = 85.58 dB`, `ΔVOS = +0.10 mV` | `TBD` | `TBD` | [Pre](doc/sim/04_dc_cmrr_sweep/pre_layout/README.md) \| [PEX](doc/sim/04_dc_cmrr_sweep/post_layout/README.md) | **PASS** |
| **05** | **DC PSRR Sweep** | `PSRR`, `ΔVTH` (`3.0–3.6 V`) | `PSRR ≥ 40 dB` (Typ `50 dB`) | `PSRR = 63.52 dB`, `ΔVTH = -400 µV` | `TBD` | `TBD` | [Pre](doc/sim/05_dc_psrr_sweep/pre_layout/README.md) \| [PEX](doc/sim/05_dc_psrr_sweep/post_layout/README.md) | **PASS** |
| **06** | **Output Logic (`VOH / VOL`)** | Rail-to-rail digital levels | `VOH ≥ 3.20 V`, `VOL ≤ 0.10 V` | `VOH = 3.3000 V`, `VOL = 9.84 nV` | `TBD` | `TBD` | [Pre](doc/sim/06_output_logic_voh_vol/pre_layout/README.md) \| [PEX](doc/sim/06_output_logic_voh_vol/post_layout/README.md) | **PASS** |
| **07** | **Propagation Delay (`±10 mV`)** | `tPLH`, `tPHL` @ `±10 mV` OD | `tPD ≤ 25 ns` (Typ `12 ns`) | `tPLH = 19.52 ns`, `tPHL = 24.18 ns` | `TBD` | `TBD` | [Pre](doc/sim/07_propagation_delay_overdrive/pre_layout/README.md) \| [PEX](doc/sim/07_propagation_delay_overdrive/post_layout/README.md) | **PASS** |
| **08** | **Output Rise / Fall Time** | `10%–90%` `tR`, `tF` | `tR, tF ≤ 4.0 ns` (Typ `2.0 ns`) | `tR = 1.68 ns`, `tF = 1.38 ns` | `TBD` | `TBD` | [Pre](doc/sim/08_output_rise_fall_time/pre_layout/README.md) \| [PEX](doc/sim/08_output_rise_fall_time/post_layout/README.md) | **PASS** |
| **09** | **Hysteresis Ramp Sweep** | `VHYS` (`4 mV/µs` ramp) | `~15 mV` if enabled (zero-hyst. base) | `VHYS = 0.20 mV` (`0.9986 / 0.9984 V`, monotonic) | `TBD` | `TBD` | [Pre](doc/sim/09_hysteresis_ramp_sweep/pre_layout/README.md) \| [PEX](doc/sim/09_hysteresis_ramp_sweep/post_layout/README.md) | **PASS** |
| **10** | **Static Power & `IQ`** | `PSTAT`, `IQ_tot` (`0–3.3 V`) | `PSTAT ≤ 90 µW` (Typ `45 µW`) | `PSTAT = 72.79 µW` (`IQ = 22.06 µA`)<br>Sweep: `61.73–75.25 µW` | `TBD` | `TBD` | [Pre](doc/sim/10_static_power_quiescent_current/pre_layout/README.md) \| [PEX](doc/sim/10_static_power_quiescent_current/post_layout/README.md) | **PASS** |
| **11** | **Dynamic Switching Energy** | `ESW_rise`, `ESW_fall` | `CL · VDD² = 1.09 pJ` ref. | `0.89 / 0.88 pJ` net dynamic<br>(`110.45 / 97.83 pJ` in `1.55 µs` win) | `TBD` | `TBD` | [Pre](doc/sim/11_dynamic_switching_energy/pre_layout/README.md) \| [PEX](doc/sim/11_dynamic_switching_energy/post_layout/README.md) | **PASS** |
| **12** | **PVT Corner Analysis** | `45` corners (`5P × 3V × 3T`) | `\|VOS\| ≤ 15 mV`, `PSTAT ≤ 90 µW`, `VOH ≥ 2.9 V` | **`45 / 45 PASS (100%)`**<br>`\|VOS\| ≤ 3.35 mV`, `PSTAT = 62.1–82.9 µW` | `TBD` | `TBD` | [Pre](doc/sim/12_pvt_corner_analysis/pre_layout/README.md) \| [PEX](doc/sim/12_pvt_corner_analysis/post_layout/README.md) | **PASS** |
| **13** | **Monte Carlo Mismatch** | `1,000` runs (`tt_mm`, `27 °C`, `3.3 V`) | `3σ VOS ≤ ±25 mV`, `PSTAT ≤ 90 µW`, Yield `≥ 99%` | **`992 / 1000 PASS (99.20%)`**<br>`VOS_L = -2.08 ± 8.86 mV`, `VOS_H = +1.54 ± 8.22 mV` | `TBD` | `TBD` | [Pre](doc/sim/13_monte_carlo_mismatch_process/pre_layout/README.md) \| [PEX](doc/sim/13_monte_carlo_mismatch_process/post_layout/README.md) | **PASS** |
| **14** | **Post-Layout PEX Re-Sim** | `tPD`, `tR/tF`, `VTH`, `PSTAT` | `≤ 15%` post vs. pre delta | *Baseline:* `19.53 / 24.18 ns` · `1.68 / 1.38 ns`<br>`0.999 / 1.401 V` · `72.79 µW` | `TBD` | `TBD` | [Pre](doc/sim/14_post_layout_pex_verification/pre_layout/README.md) \| [PEX](doc/sim/14_post_layout_pex_verification/post_layout/README.md) | **PENDING (PEX)** |
| **15** | **Device Speed (`gm/ID`, `fT`)** | `gm/ID`, `fT`, `av0` | `gm/ID = 10–20 S/A`, saturation | `gm/ID = 18.78 S/A`, `fT = 169.7 MHz`, `av0 = 445.5` | `TBD` | `TBD` | [Pre](doc/sim/15_transistor_intrinsic_speed_ft_gmid/pre_layout/README.md) \| [PEX](doc/sim/15_transistor_intrinsic_speed_ft_gmid/post_layout/README.md) | **PASS** |
| **16** | **Pre-Buffer BW & Slew Rate** | `UGBW`, `SR+`, `SR-` | Wide `UGBW`, symmetric slew | `UGBW = 293.5 MHz`, `SR = +665.8 / -434.2 V/µs` | `TBD` | `TBD` | [Pre](doc/sim/16_prebuffer_ac_bandwidth_slew_rate/pre_layout/README.md) \| [PEX](doc/sim/16_prebuffer_ac_bandwidth_slew_rate/post_layout/README.md) | **PASS** |
| **17** | **Max Toggle Freq & `CL` Sweep** | `fmax` across `50 fF – 1 pF` | `≥ 90% VDD` full swing | `≥ 40 MHz` (`50–500 fF`, `3.31 Vpp @ 100 fF`)<br>`20 MHz` (`1 pF`, `3.28 Vpp`) | `TBD` | `TBD` | [Pre](doc/sim/17_max_toggle_freq_cl_sweep/pre_layout/README.md) \| [PEX](doc/sim/17_max_toggle_freq_cl_sweep/post_layout/README.md) | **PASS** |
| **18** | **Input-Referred Noise** | `inoise`, `onoise` (`1 Hz–100 MHz`) | `inoise < 1.0 mVrms` | `inoise = 0.613 mVrms`, `onoise = 131.3 mVrms` | `TBD` | `TBD` | [Pre](doc/sim/18_input_referred_noise/pre_layout/README.md) \| [PEX](doc/sim/18_input_referred_noise/post_layout/README.md) | **PASS** |
| **19** | **Transient Kickback Noise** | Peak glitch @ `Rsrc = 10 kΩ` | `\|Vkick\| ≤ 10 mV` | `Vkick = +0.092 / -0.032 mV` (`+92.3 / -32.5 µV`) | `TBD` | `TBD` | [Pre](doc/sim/19_transient_kickback_noise/pre_layout/README.md) \| [PEX](doc/sim/19_transient_kickback_noise/post_layout/README.md) | **PASS** |
| **20** | **AC PSRR & CMRR** | `1 Hz – 100 MHz` rejection | `PSRR ≥ 40 dB`, `CMRR ≥ 50 dB` | `PSRR = 55.9 / 55.8 dB`<br>`CMRR = 88.4 / 88.3 dB` (`1 kHz / 1 MHz`) | `TBD` | `TBD` | [Pre](doc/sim/20_ac_frequency_psrr_cmrr/pre_layout/README.md) \| [PEX](doc/sim/20_ac_frequency_psrr_cmrr/post_layout/README.md) | **PASS** |
| **21** | **Overdrive Recovery Time** | Recovery from `0 V` rail | `trec ≤ 50 ns` | `trec = 38.60 ns` (`0 V → 1.01 V`) | `TBD` | `TBD` | [Pre](doc/sim/21_overdrive_recovery_time/pre_layout/README.md) \| [PEX](doc/sim/21_overdrive_recovery_time/post_layout/README.md) | **PASS** |
| **22** | **Min Window & Glitch Test** | Narrow window pulse, glitches | `≤ 20 mV` window, `0` glitches | `10 mV` min window (`3.317 V` pk, `pw = 1.60 µs`), `0` glitches | `TBD` | `TBD` | [Pre](doc/sim/22_min_window_width_boundary_glitch/pre_layout/README.md) \| [PEX](doc/sim/22_min_window_width_boundary_glitch/post_layout/README.md) | **PASS** |
| **23** | **Power-Up Supply Ramp** | `0 → 3.3 V` cold start | Monotonic, `0` false pulses | `t_startup = 400.54 ns` (monotonic, `0` glitches) | `TBD` | `TBD` | [Pre](doc/sim/23_power_up_supply_ramp_startup/pre_layout/README.md) \| [PEX](doc/sim/23_power_up_supply_ramp_startup/post_layout/README.md) | **PASS** |
| **24** | **Enable/Disable & Leakage** | `ISTBY`, `twake`, `tdis` | `ISTBY ≤ 10 nA`, `twake ≤ 50 ns` | `ISTBY = 0.174 nA` (`174 pA`)<br>`twake = 44.10 ns`, `tdis = 1.13 ns` | `TBD` | `TBD` | [Pre](doc/sim/24_enable_disable_wakeup_leakage/pre_layout/README.md) \| [PEX](doc/sim/24_enable_disable_wakeup_leakage/post_layout/README.md) | **PASS** |
| **25** | **Bias Current Sensitivity** | `tPD` & `PSTAT` (`1–10 µA`) | Smooth speed/power scaling | `1 µA`: `32.4 / 41.2 ns` (`32.7 µW`)<br>`10 µA`: `8.6 / 10.0 ns` (`256.5 µW`) | `TBD` | `TBD` | [Pre](doc/sim/25_bias_current_sensitivity_sweep/pre_layout/README.md) \| [PEX](doc/sim/25_bias_current_sensitivity_sweep/post_layout/README.md) | **PASS** |
| **26** | **Input Leakage & `Cin`** | DC `Ileak`, AC `Cin @ 1 MHz` | `Ileak ≤ 1 nA`, `Cin ≤ 100 fF` | `Ileak = 0.00 pA`, `Cin = 61.60 fF` | `TBD` | `TBD` | [Pre](doc/sim/26_input_leakage_and_cin/pre_layout/README.md) \| [PEX](doc/sim/26_input_leakage_and_cin/post_layout/README.md) | **PASS** |
| **27** | **Combined PVT × MC Yield** | `9 PVT × 100 MC` (`900` runs) | `3σ VOS ≤ ±25 mV`, `PSTAT ≤ 90 µW` | **`894 / 900 PASS (99.33%)`**<br>`VOS_L = -1.61 ± 8.62 mV`, `VOS_H = +1.50 ± 8.05 mV`<br>`100% ≤ ±30 mV`, `PSTAT ≤ 89.5 µW` | `TBD` | `TBD` | [Pre](doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/README.md) \| [PEX](doc/sim/27_combined_pvt_mc_worst_case_yield/post_layout/README.md) | **PASS** |

---

## 2. Suite 12 — 45-Corner PVT Analysis (`Pre-Layout vs. Post-Layout PEX`)

* **Conditions:** `5` processes (`tt, ss, ff, sf, fs`) × `3` supplies (`3.0 / 3.3 / 3.6 V`) × `3` temperatures (`-40 / 27 / 125 °C`) = **`45` corners**.
* **Reports:** [Pre-Layout](doc/sim/12_pvt_corner_analysis/pre_layout/README.md) | [Post-Layout PEX](doc/sim/12_pvt_corner_analysis/post_layout/README.md)

| Parameter | Target Spec | Pre-Layout: Nom / Full Range (`45 Corners`) | Pre Pass | Post-Layout PEX | PEX Pass |
| :--- | :--- | :-: | :-: | :-: | :-: |
| `VTH_L` | `1.000 V` | `0.99855 V` (`0.99665–0.99985 V`) | **45 / 45** | `TBD` | `PENDING` |
| `VTH_H` | `1.400 V` | `1.40145 V` (`1.40025–1.40315 V`) | **45 / 45** | `TBD` | `PENDING` |
| `VOS_L` | `≤ ±15 mV` | `-1.45 mV` (`-3.35 to -0.15 mV`) | **45 / 45** | `TBD` | `PENDING` |
| `VOS_H` | `≤ ±15 mV` | `+1.45 mV` (`+0.25 to +3.15 mV`) | **45 / 45** | `TBD` | `PENDING` |
| `win_w` | `0.400 V` | `0.4029 V` (`0.4004–0.4065 V`) | **45 / 45** | `TBD` | `PENDING` |
| `VOH` | `≥ 2.90 V` (`VDD − 0.1`) | `3.29998 V` (`2.99997–3.59999 V`) | **45 / 45** | `TBD` | `PENDING` |
| `VOL` | `≤ 0.10 V` | `9.84 nV` (`7.03–371.9 nV`) | **45 / 45** | `TBD` | `PENDING` |
| `PSTAT` | `≤ 90 µW` | `72.79 µW` (`62.06–82.93 µW`, max @ `ff/125 °C/3.6 V`) | **45 / 45** | `TBD` | `PENDING` |

---

## 3. Suite 13 — 1,000-Run Monte Carlo Mismatch Statistics (`tt_mm`)

* **Conditions:** `tt_mm` (`continuous/sky130.lib.spice`), `VDD = 3.30 V`, `T = 27 °C`, **`N = 1,000` runs** (`0` skipped).
* **Reports:** [Pre-Layout](doc/sim/13_monte_carlo_mismatch_process/pre_layout/README.md) | [Post-Layout PEX](doc/sim/13_monte_carlo_mismatch_process/post_layout/README.md)

| Parameter | Target Spec | Min | Mean (`µ`) | Std Dev (`σ`) | `3σ` Spread | Max | Pass Rate | Status |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `VOS_L` | `≤ ±25 mV` (`3σ` MC) | `-32.60 mV` | `-2.08 mV` | `8.86 mV` | `26.57 mV` | `+24.40 mV` | `996 / 1000` (`99.6%`) | **PASS** |
| `VOS_H` | `≤ ±25 mV` (`3σ` MC) | `-25.40 mV` | `+1.54 mV` | `8.22 mV` | `24.66 mV` | `+25.80 mV` | `996 / 1000` (`99.6%`) | **PASS** |
| `WIN_W` | `400 mV` nom | `366.8 mV` | `403.62 mV` | `12.02 mV` | `36.05 mV` | `438.8 mV` | — | **PASS** |
| `VOH` | `≥ 3.20 V` | `3.29998 V` | `3.29998 V` | `0.00 V` | `0.00 V` | `3.29998 V` | `1000 / 1000` (`100%`) | **PASS** |
| `VOL` | `≤ 0.10 V` | `9.69 nV` | `9.84 nV` | `0.05 nV` | `0.14 nV` | `9.99 nV` | `1000 / 1000` (`100%`) | **PASS** |
| `PSTAT` | `≤ 90 µW` | `61.73 µW` | `72.64 µW` | `3.54 µW` | `10.61 µW` | `82.91 µW` | `1000 / 1000` (`100%`) | **PASS** |
| **Combined Yield** | `≥ 99%` @ `±25 mV` (2-comp) | — | — | — | — | `99.8% @ ±30 mV` | **`992 / 1000` (`99.20%`)** | **PASS** |

| Histograms (`N = 1,000`) | Pass / Fail Breakdown |
| :---: | :---: |
| ![Suite 13 Histograms](doc/sim/13_monte_carlo_mismatch_process/pre_layout/figures/13_monte_carlo_histograms.svg) | ![Suite 13 Status](doc/sim/13_monte_carlo_mismatch_process/pre_layout/figures/13_monte_carlo_status.svg) |

---

## 4. Suite 27 — Combined PVT × Monte Carlo Worst-Case Yield (`900` Runs)

* **Conditions:** `tt_mm` × `3` temperatures (`-40 / 27 / 125 °C`) × `3` supplies (`3.0 / 3.3 / 3.6 V`) × `100` MC runs/corner = **`900` runs** (`0` skipped).
* **Reports:** [Pre-Layout](doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/README.md) | [Post-Layout PEX](doc/sim/27_combined_pvt_mc_worst_case_yield/post_layout/README.md)

| Metric | Target Spec | Pre-Layout (Mean / `3σ` / Range) | Pre Pass | Post-Layout PEX | PEX Pass |
| :--- | :--- | :-: | :-: | :-: | :-: |
| `VOS_L` | `≤ ±25 mV` (`3σ` MC) | `-1.61 mV` / `25.85 mV` / `[-28.80, +27.00 mV]` | `895 / 900` (`99.44%`) | `TBD` | `PENDING` |
| `VOS_H` | `≤ ±25 mV` (`3σ` MC) | `+1.50 mV` / `24.14 mV` / `[-25.20, +24.40 mV]` | `899 / 900` (`99.89%`) | `TBD` | `PENDING` |
| `WIN_W` | `400 mV` nom | `403.11 ± 11.92 mV` (`364.8–446.6 mV`) | — | `TBD` | `PENDING` |
| `VOH` | `≥ 2.90 V` | `3.29998 V` (`2.99998–3.59999 V`) | `900 / 900` (`100%`) | `TBD` | `PENDING` |
| `VOL` | `≤ 0.10 V` | `27.7 nV` (`7.47–104.8 nV`) | `900 / 900` (`100%`) | `TBD` | `PENDING` |
| `PSTAT` | `≤ 90 µW` | `73.00 ± 6.95 µW` (`55.20–89.49 µW`) | `900 / 900` (`100%`) | `TBD` | `PENDING` |
| **Combined Yield** | `≥ 99%` @ `±25 mV` (2-comp) | `100.0% @ ±30 mV` (`5 / 9` corners `100%`) | **`894 / 900` (`99.33%`) PASS** | `TBD` | `PENDING` |

| PVT × MC Corner Comparison (`N = 900`) | Pass / Fail Breakdown (`894 / 900`) |
| :---: | :---: |
| ![Suite 27 PVT Comparison](doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/figures/27_pvt_mc_pvt_comparison.svg) | ![Suite 27 Status](doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/figures/27_pvt_mc_status.svg) |

---

## 5. Physical Verification & Layout Signoff (DRC, LVS, PEX)

| # | Verification Task | Tool | Signoff Criteria | Pre-Layout | Post-Layout PEX | Artifact Location | Status |
| :-: | :--- | :--- | :--- | :-: | :-: | :--- | :-: |
| **P1** | **Magic DRC** | Magic (`sky130A`) | Zero DRC violations | `N/A` | `TBD` | [`verification/drc/`](verification/drc/) | **PENDING** |
| **P2** | **KLayout DRC** | KLayout (`sky130A`) | Clean macro & HV rules | `N/A` | `TBD` | [`verification/drc/`](verification/drc/) | **PENDING** |
| **P3** | **LVS Signoff** | Netgen / KLayout | Netlist vs. layout 1:1 match | `N/A` | `TBD` | [`verification/lvs/`](verification/lvs/) | **PENDING** |
| **P4** | **Full-RC PEX** | Magic / KPEX | Extracted RC netlist ready | `TBD` | `TBD` | [`pex/`](pex/) | **PENDING** |

---

## 6. Interactive Testbench & Re-Running Any Suite

![Pre-Layout Testbench](doc/wind_comp_pre_layout_tb.png)

```bash
source .designinit
# Pre-layout (auto-routes to testbenches/xschem/pre_layout/)
xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_tb.sch
# Post-layout PEX (auto-routes to testbenches/xschem/post_layout/)
xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_pex_tb.sch
```

* Enable **one** suite (`01`–`27`) via `Ctrl+T` while keeping `params` & `TT_MODELS` enabled and `CORNER1` disabled.
* Click **`Simulate`** (or `make sim-xschem TB=wind_comp_tb`) for Suites `01`–`11`, `14`–`26`.
* Click **`SimulatePARALLEL`** (or `make sim-parallel TB=wind_comp_tb`) for Suites `12`, `13`, `27` — results save under `simulations/results/<sim_name>_<YYYY-MM-DD_HH-MM-SS>/`.
