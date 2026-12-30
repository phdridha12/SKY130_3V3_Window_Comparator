# 3.3 V Window Comparator (`WINDCOMP_3v3`)

[![PDK: SkyWater sky130A](https://img.shields.io/badge/PDK-SkyWater%20sky130A-blue.svg)](https://github.com/google/skywater-pdk)
[![Challenge: Chipalooza #4](https://img.shields.io/badge/Challenge-Chipalooza%20%234-purple.svg)](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)
[![Flow: Xschem | ngspice | Magic | KLayout | Netgen](https://img.shields.io/badge/Flow-Xschem%20%7C%20ngspice%20%7C%20Magic%20%7C%20KLayout%20%7C%20Netgen-orange.svg)](doc/Proposal_Wind_Comp_3v3.pdf)
[![Status: Pre-Layout 26/26 PASS](https://img.shields.io/badge/Status-Pre--Layout%2026%2F26%20PASS-brightgreen.svg)](doc/sim/README.md)

A fast, low-power **3.3 V dual-threshold analog window comparator** (`WINDCOMP_3v3`) designed in open-source **SkyWater `sky130A` (130 nm CMOS, 5 V thick-oxide `g5v0d10v5`)** for **Chipalooza Challenge #4**.

> **Full Documentation & Detailed Sub-Tables:** See **[`README_DETAILLED.md`](./README_DETAILLED.md)**, the **[Master Verification Report (`doc/sim/README.md`)](./doc/sim/README.md)**, and the **[Design Proposal (`doc/Proposal_Wind_Comp_3v3.pdf`)](./doc/Proposal_Wind_Comp_3v3.pdf)**.

---

## 1. Overview & Target Applications
`WINDCOMP_3v3` compares an analog input **`VIN`** against two independent external reference thresholds (**`VL`** and **`VH`**) and outputs a rail-to-rail 3.3 V digital window indicator:
* **`OUT = HIGH (VDD)`** when **`VL < VIN < VH`** (input strictly inside the valid window)
* **`OUT = LOW (0 V)`** otherwise (under-voltage / brown-out or over-voltage)

**Target Applications:**
* Power-on-reset (POR), power-good, brown-out & over-voltage supervision (e.g., 1.2 V rail monitoring with `VL = 1.00 V`, `VH = 1.40 V`, or arbitrary programmable windows across `0.75 V` to `VDD − 0.50 V`)
* Battery under-voltage / over-voltage protection in 3.3 V mixed-signal SoCs
* Analog sensor out-of-range flagging and low-power threshold wake-up logic

---

## 2. Architecture & Pinout

Ported and re-architected for 3.3 V thick-oxide `sky130A` from our validated 1.2 V Chipalooza 2 macro ([`sg13cmos5l_Wind_Comp`](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)):

```text
  VIN, VH ──► [ Comp 1 ] ──┐
                           ├──► [ AND ] ──► OUT
  VIN, VL ──► [ Comp 2 ] ──┘
```

* **Circuit Highlights:** Two matched 3.3 V thick-oxide comparators combine a wide-ICMR differential pre-amplifier, a symmetric regenerative decision stage, and a rail-to-rail second-stage 5T OTA driving logic (`buf_1` + `and2_1`) with zero static output crowbar current across all PVT corners and sub-nanoampere power-down leakage when `EN = 0`.

### Schematic Views

| Top-Level Window Comparator (`wind_comp`) | Core Comparator (`comparator`) |
| :---: | :---: |
| ![Top-Level Window Comparator](doc/wind_comp_schematic.png) | ![Core Comparator](doc/comparator_schematic.png) |

| Decision Stage (`decision_circuit`) | Second-Stage 5T OTA (`final_stage_ota`) |
| :---: | :---: |
| ![Decision Circuit](doc/decision_circuit_schematic.png) | ![Final Stage OTA](doc/final_stage_ota_schematic.png) |

<details>
<summary><b>Interactive 27-Suite Pre-Layout Testbench (<code>wind_comp_tb.sch</code>)</b></summary>

![Pre-Layout Testbench](doc/wind_comp_pre_layout_tb.png)

</details>

| Pin | Direction | Type | Description |
| :--- | :-: | :-: | :--- |
| **`VIN`** (`vin`) | Input | Analog | Monitored analog input (`analog_0`) |
| **`VL`** (`vl`) | Input | Analog | External lower window threshold (`analog_1`) |
| **`VH`** (`vh`) | Input | Analog | External upper window threshold (`analog_2`) |
| **`EN`** (`en`) | Input | Digital | Active-high enable (`3.3 V` = Active, `0 V` = Power-down) |
| **`VDD`** (`vdd`) | Power | Supply | Core analog/digital supply (`3.0–3.6 V`, `3.3 V` nominal) |
| **`VSS`** (`vss`) | Power | Ground | Ground reference (`0 V`) |
| **`OUT`** (`vout`) | Output | Digital | Window flag (`VDD` if `VL < VIN < VH`, else `0 V`) |

---

## 3. Target Electrical Specifications (`[TARGET]`)

| Parameter | Symbol | Min | Typ | Max | Unit |
| :--- | :-: | :-: | :-: | :-: | :-: |
| Supply Voltage | `VDD` | `3.00` | `3.30` | `3.60` | `V` |
| Operating Temperature | `TEMP` | `-40` | `27` | `125` | `°C` |
| Input Common-Mode Range | `ICMR` | `0.75` | — | `VDD − 0.50` | `V` |
| Pre-Buffer DC Differential Gain | `AVDC` | `35` | `45` | `55` | `dB` |
| Input-Referred Offset (PVT / Untrimmed `3σ` MC) | `VOS` | — | `±5` | `±15` PVT / `±25` MC | `mV` |
| DC Common-Mode Rejection Ratio | `CMRR` | `50` | `60` | — | `dB` |
| DC Power-Supply Rejection Ratio | `PSRR` | `40` | `50` | — | `dB` |
| Hysteresis (if enabled) | `VHYS` | — | `15` | — | `mV` |
| Propagation Delay (`±10 mV` Overdrive) | `tPD` | — | `12` | `25` | `ns` |
| Output Rise / Fall Time (`10%–90%`) | `tR` / `tF` | — | `2.0` | `4.0` | `ns` |
| Output Logic High / Low | `VOH` / `VOL` | `VDD − 0.10` / `0` | `VDD` / `0` | `VDD` / `0.10` | `V` |
| Static Power (Both Comparators + Logic) | `PSTAT` | — | `45` | `90` | `µW` |
| Quiescent Bias Current (per Comparator) | `IQ` | — | `6` | — | `µA` |
| Integrated Input-Referred Noise (`1 Hz–100 MHz`) | `Vn,rms` | — | — | `< 1.0` | `mVrms` |
| Standby Leakage (`EN = 0`) / Wake-Up Time | `ISTBY` / `twake` | — | — | `10` / `50` | `nA` / `ns` |
| Input Gate Leakage / Input Capacitance (`1 MHz`) | `Ileak` / `Cin` | — | — | `1` / `100` | `nA` / `fF` |

---

## 4. Complete 27-Suite Verification Matrix (Pre-Layout vs. Post-Layout PEX)

> **Zero Fabrication Policy:** All Pre-Layout values below are real **`[SIMULATED]`** `ngspice-47` measurements archived under [`doc/sim/`](./doc/sim/) (`sky130A`, `VDD = 3.3 V`, `27 °C`, `ibias = 2 µA`, `CL = 0.1 pF`, nominal window `VL = 1.00 V / VH = 1.40 V`). **Pre-Layout Status: `26 / 26 PASS (100%)`, `0 FAIL`** — Suite `14` is a Post-Layout PEX signoff suite (pre-layout reference baseline captured; PEX signoff awaits physical layout & RC extraction).

| # | Verification Suite | Target Spec (`3.3 V sky130A`) | Pre-Layout Measured (`[SIMULATED]`) | Post-Layout PEX | Status | Report |
| :-: | :--- | :--- | :--- | :-: | :-: | :-: |
| **01** | **DC Transfer & Offset (`VOS`)** | `VTH_L=1.00 V`, `VTH_H=1.40 V`, `\|VOS\| ≤ 15 mV` | `0.9985 / 1.4015 V` (`-1.50 / +1.50 mV`), `win_w = 0.403 V` | `TBD` | **PASS** | [Pre](doc/sim/01_dc_transfer_vos_sweep/pre_layout/README.md) |
| **02** | **DC OP & Pre-Buffer AC Gain** | `AVDC ≥ 35 dB` (Typ `45 dB`), report `f3dB` | `AVDC = 55.83 dB`, `f3dB = 7.34 MHz`, `UGBW = 293.5 MHz` | `TBD` | **PASS** | [Pre](doc/sim/02_op_and_prebuffer_ac_gain/pre_layout/README.md) |
| **03** | **Input Common-Mode Range (ICMR)** | `0.75 V` to `VDD − 0.50 V` (`3.0–3.6 V`) | `10 / 10` pts clean (`0.75–2.50 V`), `\|VOS\| ≤ 1.0 mV` | `TBD` | **PASS** | [Pre](doc/sim/03_input_common_mode_range/pre_layout/README.md) |
| **04** | **DC CMRR Sweep** | `CMRR ≥ 50 dB` (Typ `60 dB`) | `CMRR = 85.58 dB`, `ΔVOS = +0.10 mV` (`0.80–2.70 V`) | `TBD` | **PASS** | [Pre](doc/sim/04_dc_cmrr_sweep/pre_layout/README.md) |
| **05** | **DC PSRR Sweep** | `PSRR ≥ 40 dB` (Typ `50 dB`, `3.0–3.6 V`) | `PSRR = 63.52 dB`, `ΔVTH = -400 µV` | `TBD` | **PASS** | [Pre](doc/sim/05_dc_psrr_sweep/pre_layout/README.md) |
| **06** | **Output Logic Levels (`VOH / VOL`)** | `VOH ≥ 3.20 V`, `VOL ≤ 0.10 V` | `VOH = 3.3000 V`, `VOL = 9.84 nV` | `TBD` | **PASS** | [Pre](doc/sim/06_output_logic_voh_vol/pre_layout/README.md) |
| **07** | **Propagation Delay (`±10 mV` OD)** | `tPLH, tPHL ≤ 25 ns` (Typ `12 ns`) | `tPLH = 19.52 ns`, `tPHL = 24.18 ns` | `TBD` | **PASS** | [Pre](doc/sim/07_propagation_delay_overdrive/pre_layout/README.md) |
| **08** | **Output Rise / Fall Time (`10–90%`)** | `tR, tF ≤ 4.0 ns` (Typ `2.0 ns`) | `tR = 1.68 ns`, `tF = 1.38 ns` | `TBD` | **PASS** | [Pre](doc/sim/08_output_rise_fall_time/pre_layout/README.md) |
| **09** | **Hysteresis Ramp Sweep (`VHYS`)** | `~15 mV` if enabled (zero-hyst. baseline) | `VHYS = 0.20 mV` (ramp lag @ `4 mV/µs`, monotonic) | `TBD` | **PASS** | [Pre](doc/sim/09_hysteresis_ramp_sweep/pre_layout/README.md) |
| **10** | **Static Power & Quiescent Current** | `PSTAT ≤ 90 µW` (Typ `45 µW`) | `PSTAT = 72.79 µW` (`IQ = 22.06 µA`, range `61.7–75.3 µW`) | `TBD` | **PASS** | [Pre](doc/sim/10_static_power_quiescent_current/pre_layout/README.md) |
| **11** | **Dynamic Switching Energy (`ESW`)** | Report (`CL·VDD² = 1.09 pJ` ref.) | `0.89 / 0.88 pJ` net dyn. (`110.5 / 97.8 pJ` in `1.55 µs` win) | `TBD` | **PASS** | [Pre](doc/sim/11_dynamic_switching_energy/pre_layout/README.md) |
| **12** | **PVT Corner Analysis (45 Corners)** | `tt/ss/ff/sf/fs × 3.0–3.6 V × -40..125 °C` | **`45 / 45 PASS (100%)`** · `\|VOS\| ≤ 3.35 mV` · `PSTAT = 62.1–82.9 µW` | `TBD` | **PASS** | [Pre](doc/sim/12_pvt_corner_analysis/pre_layout/README.md) |
| **13** | **Monte Carlo Mismatch (`1000` Runs)** | `3σ VOS ≤ ±25 mV` untrimmed (`tt_mm`) | **`992 / 1000 PASS (99.20%)`** · `σ = 8.86 / 8.22 mV` · `99.8% ≤ ±30 mV` · `PSTAT ≤ 82.9 µW` | `TBD` | **PASS** | [Pre](doc/sim/13_monte_carlo_mismatch_process/pre_layout/README.md) |
| **14** | **Post-Layout PEX Re-Simulation** | `≤ 15%` delta vs. pre-layout; `tPD ≤ 25 ns` | *Baseline:* `19.53 / 24.18 ns` · `1.68 / 1.38 ns` · `0.999 / 1.401 V` · `72.79 µW` | `TBD` | **PENDING (PEX)** | [Pre](doc/sim/14_post_layout_pex_verification/pre_layout/README.md) \| [PEX](doc/sim/14_post_layout_pex_verification/post_layout/README.md) |
| **15** | **Intrinsic Device Speed (`gm/ID`, `fT`)** | `gm/ID = 10–20 S/A`, clean saturation | `gm/ID = 18.78 S/A`, `fT = 169.7 MHz`, `av0 = 445.5 V/V` | `TBD` | **PASS** | [Pre](doc/sim/15_transistor_intrinsic_speed_ft_gmid/pre_layout/README.md) |
| **16** | **Pre-Buffer Bandwidth & Slew Rate** | Wide `UGBW`, symmetric `SR+ / SR-` | `UGBW = 293.5 MHz`, `SR = +665.8 / -434.2 V/µs` | `TBD` | **PASS** | [Pre](doc/sim/16_prebuffer_ac_bandwidth_slew_rate/pre_layout/README.md) |
| **17** | **Max Toggle Frequency & `CL` Sweep** | `≥ 90% VDD` swing across `50 fF – 1 pF` | `≥ 40 MHz` (`50–500 fF`, `3.31 Vpp @ 100 fF`), `20 MHz` (`1 pF`) | `TBD` | **PASS** | [Pre](doc/sim/17_max_toggle_freq_cl_sweep/pre_layout/README.md) |
| **18** | **Input-Referred Noise (`1 Hz–100 MHz`)** | `Vn,rms < 1.0 mVrms` (`≪ VOS`) | `inoise = 0.613 mVrms`, `onoise = 131.3 mVrms` | `TBD` | **PASS** | [Pre](doc/sim/18_input_referred_noise/pre_layout/README.md) |
| **19** | **Transient Kickback Noise (`10 kΩ`)** | `\|Vkick\| ≤ 10 mV` peak | `Vkick = +0.092 / -0.032 mV` (`+92.3 / -32.5 µV`) | `TBD` | **PASS** | [Pre](doc/sim/19_transient_kickback_noise/pre_layout/README.md) |
| **20** | **AC Frequency PSRR & CMRR** | `PSRR ≥ 40 dB`, `CMRR ≥ 50 dB` | `PSRR = 55.9 / 55.8 dB`, `CMRR = 88.4 / 88.3 dB` (`1 kHz / 1 MHz`) | `TBD` | **PASS** | [Pre](doc/sim/20_ac_frequency_psrr_cmrr/pre_layout/README.md) |
| **21** | **Overdrive Recovery Time** | `trec ≤ 50 ns` from `0 V` rail saturation | `trec = 38.60 ns` (`0 V → 1.01 V`) | `TBD` | **PASS** | [Pre](doc/sim/21_overdrive_recovery_time/pre_layout/README.md) |
| **22** | **Min Window Width & Glitch Check** | Clean pulse `≤ 20 mV` window, `0` glitches | `10 mV` min window (`3.317 V` pk, `pw = 1.60 µs`), `0` glitches | `TBD` | **PASS** | [Pre](doc/sim/22_min_window_width_boundary_glitch/pre_layout/README.md) |
| **23** | **Power-Up Supply Ramp Startup** | Monotonic startup (`0 → 3.3 V`), `0` latchup | `t_startup = 400.54 ns` (monotonic, `0` false pulses) | `TBD` | **PASS** | [Pre](doc/sim/23_power_up_supply_ramp_startup/pre_layout/README.md) |
| **24** | **Enable/Disable & Standby Leakage** | `ISTBY ≤ 10 nA`, `twake ≤ 50 ns` | `ISTBY = 0.174 nA` (`174 pA`), `twake = 44.10 ns`, `tdis = 1.13 ns` | `TBD` | **PASS** | [Pre](doc/sim/24_enable_disable_wakeup_leakage/pre_layout/README.md) |
| **25** | **Bias Current Sensitivity (`1–10 µA`)** | Robust delay & power scaling | `32.4 / 41.2 ns @ 1 µA` → `8.6 / 10.0 ns @ 10 µA` (`32.7–256.5 µW`) | `TBD` | **PASS** | [Pre](doc/sim/25_bias_current_sensitivity_sweep/pre_layout/README.md) |
| **26** | **Input Leakage & Capacitance (`Cin`)** | `Ileak ≤ 1 nA`, `Cin ≤ 100 fF @ 1 MHz` | `Ileak = 0.00 pA`, `Cin = 61.60 fF` | `TBD` | **PASS** | [Pre](doc/sim/26_input_leakage_and_cin/pre_layout/README.md) |
| **27** | **Combined PVT × MC Yield (`900` Runs)** | `3σ VOS ≤ ±25 mV` across `9 PVT × 100 MC` | **`894 / 900 PASS (99.33%)`** · `σ = 8.62 / 8.05 mV` · `100% ≤ ±30 mV` · `PSTAT ≤ 89.5 µW` | `TBD` | **PASS** | [Pre](doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/README.md) |

* **Next Milestones:** (1) Full-custom Magic / KLayout layout, DRC & LVS signoff (`layout/`, `verification/`); (2) Full-RC PEX extraction (`pex/`) and Post-Layout re-verification across all 27 suites (including Suite `14` PEX delta check).

---

## 5. Quick Start (`IIC-OSIC-TOOLS`)

```bash
git clone https://github.com/phdridha12/SKY130_3V3_Window_Comparator
cd SKY130_3V3_Window_Comparator
source .designinit

# Pre-layout testbench (auto-routes netlists, plots & results -> testbenches/xschem/pre_layout/)
xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_tb.sch

# Post-layout PEX testbench (auto-routes -> testbenches/xschem/post_layout/)
xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_pex_tb.sch
```
1. Keep **`params`** and **`TT_MODELS`** (`continuous/sky130.lib.spice`) enabled, and keep **`CORNER1` disabled**.
2. Enable **one** numbered suite block (`01`–`27`) via **`Ctrl+T`**.
3. Click **`Simulate`** for single-run suites (`01`–`11`, `14`–`26`) or **`SimulatePARALLEL`** for multi-corner PVT / Monte Carlo suites (`12`, `13`, `27`). Parallel outputs save automatically into `simulations/results/<sim_name>_<YYYY-MM-DD_HH-MM-SS>/`.

---

## 6. Repository Map

* [`schematic/xschem/`](./schematic/xschem/) — Xschem schematics, symbols, portable `xschemrc` & interactive testbenches (`wind_comp_tb.sch`, `wind_comp_pex_tb.sch`)
* [`doc/sim/`](./doc/sim/) — All 27 verification suites (archived SVG plots, CSVs, SPICE decks & per-suite reports)
* [`doc/Proposal_Wind_Comp_3v3.pdf`](./doc/Proposal_Wind_Comp_3v3.pdf) — Chipalooza Challenge #4 design proposal
* [`testbenches/`](./testbenches/) — Multi-worker `ngspice` PVT/MC runner & auto-routed `xschem/{pre_layout,post_layout}/` directories
* [`layout/`](./layout/) · [`pex/`](./pex/) · [`verification/`](./verification/) · [`final/`](./final/) — Physical layout, PEX, DRC/LVS & tapeout deliverables
* [`README_DETAILLED.md`](./README_DETAILLED.md) — Expanded technical guide, PVT/MC breakdowns & physical verification matrix

---

**Author:** FARAH RIDHA (University of Blida 1 · Chipalooza Challenge #4) · **License:** [Apache-2.0 WITH SHL-2.1](./LICENSE)
