# 3.3 V Window Comparator (`WINDCOMP_3v3`)

[![PDK: SkyWater sky130A](https://img.shields.io/badge/PDK-SkyWater%20sky130A-blue.svg)](https://github.com/google/skywater-pdk)
[![Challenge: Chipalooza #4](https://img.shields.io/badge/Challenge-Chipalooza%20%234-purple.svg)](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)
[![Flow: Xschem | ngspice | Magic | KLayout | Netgen](https://img.shields.io/badge/Flow-Xschem%20%7C%20ngspice%20%7C%20Magic%20%7C%20KLayout%20%7C%20Netgen-orange.svg)](doc/Proposal_Wind_Comp_3v3.pdf)
[![Status: Pre-Layout 26/27 PASS](https://img.shields.io/badge/Status-Pre--Layout%2026%2F27%20PASS-brightgreen.svg)](doc/sim/README.md)

A fast, low-power **3.3 V dual-threshold analog window comparator** (`WINDCOMP_3v3`) in open-source **SkyWater `sky130A` (130 nm CMOS, 5 V thick-oxide `g5v0d10v5`)** for **Chipalooza Challenge #4** (`200 µm × 200 µm` tiny slot).

> **Looking for the full 27-suite breakdown, PVT/MC tables & step-by-step flow?** See **[`README_DETAILLED.md`](./README_DETAILLED.md)** and the **[Master Verification Report (`doc/sim/README.md`)](./doc/sim/README.md)**.

---

## What It Does
`WINDCOMP_3v3` compares an analog input **`VIN`** against two external thresholds (**`VL`** and **`VH`**) and outputs a rail-to-rail 3.3 V digital flag:
* **`OUT = HIGH (VDD)`** when **`VL < VIN < VH`** (input inside valid window)
* **`OUT = LOW (0 V)`** otherwise (under-voltage / brown-out or over-voltage)

**Target Applications:** 1.2 V rail POR / power-good / brown-out & over-voltage supervision (`VL = 1.00 V`, `VH = 1.40 V`), battery UV/OV monitoring, and general analog level supervision across the full `0.75 V` to `VDD − 0.5 V` common-mode range.

---

## Key Performance Summary (Pre-Layout `ngspice-47`)

> All numbers below are real **`[SIMULATED]`** pre-layout results (`sky130A`, `VDD = 3.3 V`, `27 °C`, `ibias = 2 µA`, `CL = 0.1 pF`, nominal window `VL = 1.00 V / VH = 1.40 V`). Post-layout PEX and silicon measurements remain pending.

| Parameter | Target Spec | Pre-Layout Measured (`[SIMULATED]`) | Status |
| :--- | :--- | :--- | :-: |
| **Supply / Temperature** | `3.0–3.6 V` · `−40..125 °C` | Verified across **45 / 45 PVT corners** (`100%` pass) | **PASS** |
| **Threshold Offset (`VOS`)** | `≤ ±15 mV` PVT · `≤ ±25 mV` `3σ` MC | **`−1.50 / +1.50 mV`** typ · **`≤ 3.35 mV`** (45 PVT) · **`σ = 8.73 / 8.18 mV`** (`992/1000 = 99.2%` @ `±25 mV`, `100%` @ `±28 mV`) | **PASS** |
| **Input Common-Mode Range** | `0.75 V` to `VDD − 0.5 V` | **`0.75–2.50 V`** (`10/10` pts @ `3.0 & 3.6 V`, `\|VOS\| ≤ 1 mV`) | **PASS** |
| **Pre-Buffer Gain & BW** | `≥ 35 dB` (Typ `45 dB`) | **`55.83 dB`** · `f3dB = 7.34 MHz` · `UGBW = 293.5 MHz` | **PASS** |
| **DC CMRR / PSRR** | `≥ 50 dB` / `≥ 40 dB` | **`85.58 dB`** / **`63.52 dB`** | **PASS** |
| **Propagation Delay (`±10 mV`)** | `≤ 25 ns` (Typ `12 ns`) | **`tPLH = 19.52 ns`** · **`tPHL = 24.18 ns`** (`@ ibias = 2 µA`) | **PASS** |
| **Output Rise / Fall (`10–90%`)** | `≤ 4.0 ns` (Typ `2.0 ns`) | **`1.68 ns`** / **`1.38 ns`** | **PASS** |
| **Output Logic (`VOH / VOL`)** | `≥ VDD−0.1 V` / `≤ 0.1 V` | **`3.3000 V`** / **`9.84 nV`** (rail-to-rail across 45 PVT) | **PASS** |
| **Static Power (`PSTAT`)** | `≤ 90 µW` (Typ `45 µW`) | **`72.79 µW`** (`22.06 µA`) typ · **`62.1–82.9 µW`** across 45 PVT | **PASS** |
| **Dynamic Switching Energy** | Report (`CL·VDD² = 1.09 pJ`) | **`0.89 / 0.88 pJ`** net dynamic (`110.5 / 97.8 pJ` in `1.55 µs` win) | **PASS** |
| **Input Noise / Kickback** | `< 1 mVrms` / `≤ 10 mV` | **`0.613 mVrms`** (`1 Hz–100 MHz`) · **`+0.092 / −0.032 mV`** (`10 kΩ`) | **PASS** |
| **Toggle Rate / Min Window** | Full swing / `≤ 20 mV` | **`≥ 40 MHz`** (`50–500 fF`), **`20 MHz`** (`1 pF`) · **`10 mV`** (`0` glitches) | **PASS** |
| **Standby Leakage / Wake-Up** | `≤ 10 nA` / `≤ 50 ns` | **`0.174 nA`** (`174 pA`) · **`44.10 ns`** wake / **`1.13 ns`** disable | **PASS** |
| **Input Leakage / `Cin`** | `≤ 1 nA` / `≤ 100 fF` | **`0.00 pA`** · **`61.60 fF`** (`@ 1 MHz`) | **PASS** |

---

## Architecture & Pinout

Ported and scaled from our validated 1.2 V Chipalooza 2 macro ([`sg13cmos5l_Wind_Comp`](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)) to 3.3 V thick-oxide `sky130A`:

```text
  VIN, VH ──► [ Comparator 1: Diff Pair → Decision Stage → NMOS-Input 5T OTA → HVL Buffer ] ──┐
                                                                                               ├──► [ HVL AND2 ] ──► OUT
  VIN, VL ──► [ Comparator 2: Diff Pair → Decision Stage → NMOS-Input 5T OTA → HVL Buffer ] ──┘
```

* **3.3 V Key Design Upgrades:** (1) `final_stage_ota` uses a 7-FET **NMOS-input / PMOS-load 5T OTA** driven directly from `ibias_en`, delivering full `0 V ↔ VDD` swing into `sky130_fd_sc_hvl__buf_1` with zero static crowbar shoot-through across all 45 PVT corners (`max 82.9 µW @ ff/125 °C/3.6 V`); (2) low-offset mismatch sizing (`comparator` `4.0/1.0 m=4` input pair + `1.2/2.2 m=2` PMOS mirror matched 1:1 to `decision_circuit` `M1`) and a sub-unity cross-coupled decision pair (`M3/M2 = 0.892`, `m=2`) cut random `VOS` spread by `3.4×` while guaranteeing monotonic zero-hysteresis switching across mismatch and keeping `tPD ≤ 25 ns`.

| Pin | Dir | Type | Function |
| :--- | :-: | :-: | :--- |
| `VIN`, `VL`, `VH` | In | Analog | Monitored input, lower threshold, upper threshold |
| `EN` | In | Digital | Active-high enable (`3.3 V` = Active, `0 V` = Power-down) |
| `VDD`, `VSS` | Power | Supply | `3.3 V` supply (`3.0–3.6 V`) and `0 V` ground |
| `OUT` | Out | Digital | Window flag: `VDD` if `VL < VIN < VH`, else `0 V` |

---

## Verification Status

| Stage | Progress | Summary | Detailed Report |
| :--- | :-: | :--- | :--- |
| **Pre-Layout Core (`01`–`11`)** | **11 / 11 PASS** | DC, AC, ICMR, CMRR, PSRR, `VOH/VOL`, `tPD`, `tR/tF`, Hysteresis, Power, Energy | [`doc/sim/README.md`](./doc/sim/README.md) |
| **Pre-Layout PVT (`12`)** | **45 / 45 PASS** | `tt/ss/ff/sf/fs × −40/27/125 °C × 3.0/3.3/3.6 V` (`100%` pass, `0` fails) | [`doc/sim/12_pvt_corner_analysis/`](./doc/sim/12_pvt_corner_analysis/pre_layout/README.md) |
| **Pre-Layout Extended (`14`–`26`)** | **13 / 13 PASS** | PEX ref, `gm/ID`, slew, `fmax` (`40 MHz`), noise (`0.61 mVrms`), kickback (`<0.1 mV`), AC PSRR/CMRR, recovery, startup, leakage (`174 pA`), `Cin` | [`doc/sim/README.md`](./doc/sim/README.md) |
| **Pre-Layout Monte Carlo (`13`)** | **992 / 1000 PASS** | `tt_mm` (`1000 runs`, `0` skipped): `99.20%` joint @ `±25 mV` (`99.5%/99.7%` per comp, `100%` @ `±28 mV`), `PSTAT ≤ 84.9 µW` | [`doc/sim/13_monte_carlo_mismatch_process/`](./doc/sim/13_monte_carlo_mismatch_process/pre_layout/README.md) |
| **Pre-Layout PVT × MC (`27`)** | **Pending** | 450-run combined 9 PVT × 50 MC worst-case yield (`tt_mm`) | [`doc/sim/27_combined_pvt_mc_worst_case_yield/`](./doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/README.md) |
| **Layout, DRC, LVS & PEX** | **Pending** | Manual Magic/KLayout layout, DRC/LVS signoff, and full post-layout PEX (`01`–`27`) | [`README_DETAILLED.md`](./README_DETAILLED.md#95-physical-verification--layout-signoff-drc-lvs-pex) |

---

## Quick Start (`IIC-OSIC-TOOLS`, 100% Portable)

```bash
git clone https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator.git
cd Chipalooza4_SKY130_3V3_Window_Comparator
source .designinit
# Pre-layout testbench (auto-routes netlists, plots & results -> testbenches/xschem/pre_layout/)
xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_tb.sch
# Post-layout PEX testbench (auto-routes -> testbenches/xschem/post_layout/)
xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_pex_tb.sch
```
1. Keep **`params`** and **`TT_MODELS`** (`continuous/sky130.lib.spice`) enabled, and keep **`CORNER1` disabled**.
2. Enable **one** numbered suite block (`01`–`27`) via **`Ctrl+T`**.
3. Click **`Simulate`** for single-run suites (`01`–`11`, `14`–`26`) or **`SimulatePARALLEL`** for multi-corner PVT / Monte Carlo suites (`12`, `13`, `27`). Parallel results save automatically under `simulations/results/<sim_name>_<YYYY-MM-DD_HH-MM-SS>/`.

---

## Repository Map

* [`schematic/xschem/`](./schematic/xschem/) — Xschem schematics & symbols (`wind_comp`, `comparator`, `decision_circuit`, `final_stage_ota`, testbenches)
* [`doc/sim/`](./doc/sim/) — All 27 verification suites (archived waveforms, SVG plots, CSVs & per-suite reports)
* [`doc/Proposal_Wind_Comp_3v3.pdf`](./doc/Proposal_Wind_Comp_3v3.pdf) — Chipalooza Challenge #4 design proposal ([LaTeX source](./doc/proposal/))
* [`testbenches/`](./testbenches/) — Parallel `ngspice` PVT/MC engine & Xschem simulation directories
* [`layout/`](./layout/) · [`pex/`](./pex/) · [`verification/`](./verification/) · [`final/`](./final/) — Physical layout, PEX, DRC/LVS, and tapeout deliverables
* [`README_DETAILLED.md`](./README_DETAILLED.md) — Complete technical documentation & full 27-suite verification tables

---

**Author:** FARAH RIDHA (University of Blida 1 · Chipalooza Challenge #4) · **License:** [Apache-2.0 WITH SHL-2.1](./LICENSE)
