# 3.3 V Window Comparator (`WINDCOMP_3v3`)

[![PDK: SkyWater sky130A](https://img.shields.io/badge/PDK-SkyWater%20sky130A-blue.svg)](https://github.com/google/skywater-pdk)
[![Challenge: Chipalooza #4](https://img.shields.io/badge/Challenge-Chipalooza%20%234-purple.svg)](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)
[![Flow: Xschem | ngspice | Magic | KLayout | Netgen](https://img.shields.io/badge/Flow-Xschem%20%7C%20ngspice%20%7C%20Magic%20%7C%20KLayout%20%7C%20Netgen-orange.svg)](doc/Proposal_Wind_Comp_3v3.pdf)
[![Status: Pre-Layout 12/27 PASS](https://img.shields.io/badge/Status-Pre--Layout%2012%2F27%20PASS-brightgreen.svg)](doc/sim/README.md)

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
| **Threshold Offset (`VOS`)** | `≤ ±15 mV` (Typ `±5 mV`) | **`−1.50 / +1.50 mV`** typ · **`≤ 2.95 mV`** across 45 PVT | **PASS** |
| **Input Common-Mode Range** | `0.75 V` to `VDD − 0.5 V` | **`0.75–2.50 V`** (`10/10` pts @ `3.0 & 3.6 V`, `\|VOS\| ≤ 1 mV`) | **PASS** |
| **Pre-Buffer Gain & BW** | `≥ 35 dB` (Typ `45 dB`) | **`56.44 dB`** · `f3dB = 5.18 MHz` · `UGBW = 444.5 MHz` | **PASS** |
| **DC CMRR / PSRR** | `≥ 50 dB` / `≥ 40 dB` | **`79.55 dB`** / **`63.52 dB`** | **PASS** |
| **Propagation Delay (`±10 mV`)** | `≤ 25 ns` (Typ `12 ns`) | **`tPLH = 13.44 ns`** · **`tPHL = 17.96 ns`** (`≤ 20.7 ns` PVT) | **PASS** |
| **Output Rise / Fall (`10–90%`)** | `≤ 4.0 ns` (Typ `2.0 ns`) | **`1.67 ns`** / **`1.37 ns`** | **PASS** |
| **Output Logic (`VOH / VOL`)** | `≥ VDD−0.1 V` / `≤ 0.1 V` | **`3.3000 V`** / **`9.84 nV`** (rail-to-rail across 45 PVT) | **PASS** |
| **Static Power (`PSTAT`)** | `≤ 90 µW` (Typ `45 µW`) | **`57.62 µW`** (`17.46 µA`) typ · **`46.0–69.4 µW`** across 45 PVT | **PASS** |
| **Dynamic Switching Energy** | Report (`CL·VDD² = 1.09 pJ`) | **`0.80 / 0.83 pJ`** net dynamic (`91.2 / 76.9 pJ` in `1.55 µs` win) | **PASS** |

---

## Architecture & Pinout

Ported and scaled from our validated 1.2 V Chipalooza 2 macro ([`sg13cmos5l_Wind_Comp`](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)) to 3.3 V thick-oxide `sky130A`:

```text
  VIN, VH ──► [ Comparator 1: Diff Pair → Decision Stage → NMOS-Input 5T OTA → HVL Buffer ] ──┐
                                                                                               ├──► [ HVL AND2 ] ──► OUT
  VIN, VL ──► [ Comparator 2: Diff Pair → Decision Stage → NMOS-Input 5T OTA → HVL Buffer ] ──┘
```

* **3.3 V Key Design Upgrade:** `final_stage_ota` uses a 7-FET **NMOS-input / PMOS-load 5T OTA** driven directly from `ibias_en`, delivering full `0 V ↔ VDD` swing into `sky130_fd_sc_hvl__buf_1` with zero static crowbar shoot-through across all 45 PVT corners (`max 69.4 µW @ 125 °C / 3.6 V`).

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
| **Pre-Layout Extended (`13`–`27`)** | **0 / 15** (`Pending`) | 200-run `tt_mm` MC (`13`), `gm/ID`, noise, kickback, AC PSRR/CMRR, startup, yield (`27`) | [`README_DETAILLED.md`](./README_DETAILLED.md#9-simulation-results-pre-layout-vs-post-layout-pex) |
| **Layout, DRC, LVS & PEX** | **Pending** | Manual Magic/KLayout layout, DRC/LVS signoff, and full post-layout PEX (`01`–`27`) | [`README_DETAILLED.md`](./README_DETAILLED.md#95-physical-verification--layout-signoff-drc-lvs-pex) |

---

## Quick Start (`IIC-OSIC-TOOLS`)

```bash
source .designinit
# Open pre-layout testbench (27 selectable simulation blocks)
xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_tb.sch
```
1. Keep **`params`** and **`TT_MODELS`** (`continuous/sky130.lib.spice`) enabled, and keep **`CORNER1` disabled**.
2. Enable **one** numbered suite block (`01`–`27`) via **`Ctrl+T`**.
3. Click **`Simulate`** for single-run suites (`01`–`11`, `14`–`26`) or **`SimulatePARALLEL`** for multi-corner PVT / Monte Carlo suites (`12`, `13`, `27`).

---

## Repository Map

* [`schematic/xschem/`](./schematic/xschem/) — Xschem schematics & symbols (`wind_comp`, `comparator`, `decision_circuit`, `final_stage_ota`, testbenches)
* [`doc/sim/`](./doc/sim/) — All 27 verification suites (archived waveforms, SVG plots, CSVs & per-suite reports)
* [`doc/Proposal_Wind_Comp_3v3.pdf`](./doc/Proposal_Wind_Comp_3v3.pdf) — Chipalooza Challenge #4 design proposal ([LaTeX source](./doc/proposal/))
* [`doc/notes/`](./doc/notes/) — Porting guide ([`PORTING_GUIDE_IHP_TO_SKY130.md`](./doc/notes/PORTING_GUIDE_IHP_TO_SKY130.md)) & $g_m/I_D$ sizing notes ([`SIZING_GM_ID.md`](./doc/notes/SIZING_GM_ID.md))
* [`testbenches/`](./testbenches/) — Parallel `ngspice` PVT/MC engine & Xschem simulation directories
* [`layout/`](./layout/) · [`pex/`](./pex/) · [`verification/`](./verification/) · [`final/`](./final/) — Physical layout, PEX, DRC/LVS, and tapeout deliverables
* [`README_DETAILLED.md`](./README_DETAILLED.md) — Complete technical documentation & full 27-suite verification tables

---

**Author:** FARAH RIDHA (University of Blida 1 · Chipalooza Challenge #4) · **License:** [Apache-2.0 WITH SHL-2.1](./LICENSE)
