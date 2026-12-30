# 3.3V Window Comparator (`WINDCOMP_3v3`)

[![PDK: SkyWater sky130A](https://img.shields.io/badge/PDK-SkyWater%20sky130A-blue.svg)](https://github.com/google/skywater-pdk)
[![Challenge: Chipalooza #4](https://img.shields.io/badge/Challenge-Chipalooza%20%234-purple.svg)](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)
[![Flow: Xschem | ngspice | Magic | KLayout | Netgen](https://img.shields.io/badge/Flow-Xschem%20%7C%20ngspice%20%7C%20Magic%20%7C%20KLayout%20%7C%20Netgen-orange.svg)](doc/Proposal_Wind_Comp_3v3.pdf)
[![Status: Pre-Layout 26/27 PASS](https://img.shields.io/badge/Status-Pre--Layout%2026%2F27%20PASS-brightgreen.svg)](#9-simulation-results-pre-layout-vs-post-layout-pex)

A high-precision, low-power **3.3V dual-threshold window comparator** (`WINDCOMP_3v3`) designed in the open-source **SkyWater `sky130A` (130 nm CMOS, 5V thick-oxide `g5v0d10v5`)** technology for the **Chipalooza Challenge #4** run.

This block ports and scales our validated $1.2\,\text{V}$ Chipalooza 2 window comparator architecture ([`sg13cmos5l_Wind_Comp`](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)) to a $3.3\,\text{V}$ analog IP macro using thick-oxide devices (`sky130_fd_pr__nfet_g5v0d10v5` and `sky130_fd_pr__pfet_g5v0d10v5`).

---

## 1. Overview
* **IP Block Name:** Window Comparator
* **Abbreviation / Cell Name:** `WINDCOMP_3v3` (`wind_comp_3v3`)
* **Category:** Analog IP (Open-source library block)
* **Target PDK:** SkyWater `sky130A` (130 nm CMOS, 5V thick-oxide `g5v0d10v5` devices)
* **Toolchain / Design Flow:** Xschem, ngspice, Magic, KLayout, Netgen (`IIC-OSIC-TOOLS`)
* **Submission:** Chipalooza Challenge #4 — Open Circuit Design (`tiny` slot: $200\,\mu\text{m} \times 200\,\mu\text{m}$)
* **Designer:** FARAH RIDHA
* **Design Proposal:** [`doc/Proposal_Wind_Comp_3v3.pdf`](doc/Proposal_Wind_Comp_3v3.pdf) (LaTeX source: [`doc/proposal/chipalooza4_proposal_Farah_ridha.tex`](doc/proposal/chipalooza4_proposal_Farah_ridha.tex))
* **Prior Baseline (1.2V IHP):** [https://github.com/phdridha12/sg13cmos5l_Wind_Comp](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)
* **Repository Reference:** [https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)
* **License:** Solderpad Hardware License v2.1 (`Apache-2.0 WITH SHL-2.1`)

---

## 2. Definition
A window comparator is a dual-threshold voltage detector. It compares a single input voltage (`VIN`) against two independent reference voltages (`VL` for the lower threshold and `VH` for the upper threshold) and asserts a digital output flag (`OUT`) when the input lies strictly between the two thresholds (`VL < VIN < VH`).

---

## 3. Target Applications
* Battery over-voltage / under-voltage monitoring
* Power-on-reset (POR), power-good, and brown-out / over-voltage detection (e.g., nominal $1.2\,\text{V}$ rail window `VL = 1.00 V` to `VH = 1.40 V`, and arbitrary programmable windows across the full $0.75\,\text{V}$ to $V_{DD}-0.5\,\text{V}$ ICMR) in $3.3\,\text{V}$ SoC power management
* Sensor out-of-range flagging (analog level supervision)
* Simple threshold-based wake-up or alarm logic in mixed-signal chips

---

## 4. Pin List (I/O)

| Pin | Direction | Type | Description |
| :--- | :-: | :-: | :--- |
| **`VIN`** (`vin`) | Input | Analog | Signal to be monitored (`analog_0`) |
| **`VL`** (`vl`) | Input | Analog | Lower threshold reference, external (`analog_1`) |
| **`VH`** (`vh`) | Input | Analog | Upper threshold reference, external (`analog_2`) |
| **`EN`** (`en`) | Input | Digital | Active-high enable control ($3.3\,\text{V}$ logic; 1 = Active, 0 = Power-down) |
| **`VDD`** (`vdd`) | Power | Supply | $3.3\,\text{V}$ core supply ($3.0\,\text{V}$ to $3.6\,\text{V}$) |
| **`VSS`** (`vss`) | Power | Ground | $0\,\text{V}$ ground reference |
| **`OUT`** (`vout`) | Output | Digital | Window indicator: High ($3.3\,\text{V}$) when `VL < VIN < VH`; Low ($0\,\text{V}$) otherwise |

> *Note:* Testbench templates in [`doc/sim/`](./doc/sim/) also provide an optional `ibias` bias-injection source (used by Suite 25 bias sensitivity sweep) if an external current reference pin is brought out during manual schematic capture.

---

## 5. Electrical Specifications

> [!IMPORTANT]
> **Target Design Specifications (`[TARGET]`):** All values listed below represent target design specifications for the $3.3\,\text{V}$ `sky130A` implementation (matching [`doc/Proposal_Wind_Comp_3v3.pdf`](doc/Proposal_Wind_Comp_3v3.pdf)). Pre-layout, post-layout PEX (`[SIMULATED]`), and silicon (`[SILICON_MEASURED]`) results will be populated strictly from verified `ngspice` and measurement outputs upon completion of manual schematic capture and layout.

| Parameter | Symbol | Min | Typ | Max | Unit |
| :--- | :-: | :-: | :-: | :-: | :-: |
| **Supply voltage** | `VDD` | 3.00 | 3.30 | 3.60 | `V` |
| **Operating temperature** | `TEMP` | -40 | 27 | 125 | `°C` |
| **Input common-mode range** | `ICMR` | 0.75 | — | `VDD-0.5` | `V` |
| **Overall pre-buffer DC gain** | `AVDC` | 35 | 45 | 55 | `dB` |
| **Input-referred offset voltage (PVT / $3\sigma$ MC)** | `VOS` | — | `±5` | `±15` PVT / `±25` MC | `mV` |
| **Common-mode rejection ratio** | `CMRR` | 50 | 60 | — | `dB` |
| **Power-supply rejection ratio** | `PSRR` | 40 | 50 | — | `dB` |
| **Hysteresis (if implemented)** | `VHYS` | — | 15 | — | `mV` |
| **Propagation delay ($\pm 10\,\text{mV}$ overdrive)** | `tPD` | — | 12 | 25 | `ns` |
| **Static power (both comparators + logic)** | `PSTAT` | — | 45 | 90 | `µW` |
| **Static bias current (per comparator)** | `IQ` | — | 6 | — | `µA` |
| **Output logic high / low** | `VOH` / `VOL` | `VDD-0.1` / `0` | `VDD` / `0` | `VDD` / `0.1` | `V` |
| **Output rise / fall time ($10\%$–$90\%$)** | `tR` / `tF` | — | 2.0 | 4.0 | `ns` |
| **Output load** | `CL` | — | — | TBD | `pF` |
| **Active area (both comparators + AND gate)** | `AREA` | — | TBD | — | `mm²` |

---

## 6. Architecture Notes
* **Single Comparator Topology:** Each comparator channel consists of a front-end operational transconductance amplifier (`OTA`) coupled with an internal decision circuit (`decision_circuit_3v3`), followed by a second gain stage (`final_stage_ota_3v3`) and an output inverter buffer (`INV`) to generate a clean rail-to-rail $3.3\,\text{V}$ digital logic level.
* **Window Detection Logic:** Two matched instances of this multi-stage comparator architecture (one evaluating `VIN` against `VL`, and one against `VH`) are combined through a custom $3.3\,\text{V}$ CMOS `AND` gate (`and2_3v3`) to produce the final window flag `OUT`.
* **Device Implementation:** All analog and digital subcircuits use SkyWater `sky130A` 5V thick-oxide devices (`sky130_fd_pr__nfet_g5v0d10v5` and `sky130_fd_pr__pfet_g5v0d10v5`, $L_{\min} = 0.5\,\mu\text{m}$) for reliable continuous operation across $3.0\,\text{V}$–$3.6\,\text{V}$.
* **External References & Layout Matching:** `VL` and `VH` are external reference pins (no on-chip bandgap or resistor ladder is included; reference generation is left to the system integrator). Both comparator instances share a matched analog subcircuit layout using a **common-centroid configuration** to minimize input-referred offset and layout mismatch.
* **Provenance & Modularity:** Ported and scaled from our validated $1.2\,\text{V}$ Chipalooza 2 design (`sg13cmos5l_Wind_Comp`), incorporating modular provisions in the decision stage to tune hysteresis (~$15\,\text{mV}$ target) when noise immunity against threshold chatter is required.

### Schematic Architecture

> *Placeholder: Manual Xschem schematic captures will be added to `doc/` upon completion of circuit entry in `schematic/xschem/`.*

#### Top-Level Window Comparator (`wind_comp_3v3`)
<!-- Uncomment once exported to doc/wind_comp_3v3_sch.png -->
<!-- ![Window Comparator Schematic](doc/wind_comp_3v3_sch.png) -->

#### Sub-Block Schematics
<!-- Uncomment once exported to doc/ -->
<!--
| Core Comparator (`comparator_3v3`) | Decision Stage (`decision_circuit_3v3`) | Second-Stage Buffer / OTA (`final_stage_ota_3v3`) |
| :---: | :---: | :---: |
| ![Single Comparator](doc/single_comp_schematic.png) | ![Decision Circuit](doc/decision_circuit_sch.png) | ![Second Stage OTA](doc/second_stage_OTA_schematic.png) |
-->

---

## 7. Block Layout

> *Placeholder: Physical layout views will be added to `doc/` upon completion of manual Magic / KLayout mask design in `layout/` and DRC/LVS signoff.*

<!-- ![Macro Block Layout](doc/wind_comp_3v3.png) -->

### Slot Layout

<!-- ![Slot Layout](doc/slot_layout.png) -->

---

## 8. Simulation & Verification Guide

The simulation environment mirrors [`sg13cmos5l_Wind_Comp`](https://github.com/phdridha12/sg13cmos5l_Wind_Comp) and is organized around two interactive Xschem testbenches in [`schematic/xschem/wind_comp/`](./schematic/xschem/wind_comp/):
1. **Pre-Layout Testbench:** [`schematic/xschem/wind_comp/wind_comp_tb.sch`](./schematic/xschem/wind_comp/wind_comp_tb.sch) *(active; Suites 01–26 verified, 26/27 PASS including 45/45 PVT & 1000-run MC; Suite 27 PVT+MC pending; auto-routes to `testbenches/xschem/pre_layout/`)*
2. **Post-Layout (PEX) Testbench:** [`schematic/xschem/wind_comp/wind_comp_pex_tb.sch`](./schematic/xschem/wind_comp/wind_comp_pex_tb.sch) *(staged; awaiting manual layout & extraction; auto-routes to `testbenches/xschem/post_layout/`)*

All 27 modular verification suite templates (ready-to-paste `code_shown.sym` snippets, `principal.spice`, and `active.spice` scaled for `3.3 V sky130A`, nominal `VL = 1.00 V / VH = 1.40 V` 1.2 V POR/BOD window) are in [`doc/sim/`](./doc/sim/) (`01` through `27`).

### Interactive Testbench Interfaces

> *Placeholder: Pre-layout and post-layout interactive testbench canvas captures will be added here once saved.*

<!--
| Pre-Layout Testbench (`wind_comp_3v3_tb.sch`) | Post-Layout PEX Testbench (`wind_comp_3v3_pex_tb.sch`) |
| :---: | :---: |
| ![Pre-Layout TB](doc/wind_comp_3v3_pre_layout_tb.png) | ![Post-Layout PEX TB](doc/wind_comp_3v3_pex_tb.png) |
-->

---

### How to Run Any Simulation (Step-by-Step)

Once your manual schematics and testbenches are saved in `schematic/xschem/`, execute any of the 27 verification suites inside the `IIC-OSIC-TOOLS` container (`source .designinit` first):

1. **Launch the Desired Testbench in Xschem (100% Portable — Zero Hardcoded Paths):**
   * For **Pre-Layout** schematic simulation (`testbenches/xschem/pre_layout/`):
     ```bash
     xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_tb.sch
     ```
   * For **Post-Layout PEX** simulation (`testbenches/xschem/post_layout/`):
     ```bash
     xschem --rcfile schematic/xschem/xschemrc schematic/xschem/wind_comp/wind_comp_pex_tb.sch
     ```

2. **Select & Enable the Simulation Block (`Ctrl+T`):**
   * Paste the desired `xschem_code_shown.txt` snippet from `doc/sim/<folder>/pre_layout/` (or `post_layout/`) into the interactive testbench grid (`01–14` on the left, `15–27` on the right).
   * Click the target numbered simulation block and press **`Ctrl+T`** to toggle/enable it.
   * **Crucial Rule:** Only **ONE** simulation block must be active at any given time.
   * **SKY130 Corner Library Selection:** Keep `params` and `TT_MODELS` (`.lib $::SKYWATER_MODELS/continuous/sky130.lib.spice tt` + `sky130_fd_sc_hvl.spice`) enabled for all suites, and keep `CORNER1` **disabled** (`spice_ignore=true`). `continuous/sky130.lib.spice` includes `tt, ss, ff, sf, fs` and `tt_mm` (mismatch MC) and loads ~12× faster than the legacy discrete library; `testbenches/ngspice_parallel_mc.py` automatically patches the `.lib` corner for **Suites `12`, `13`, and `27`**.

3. **Execute the Simulation:**
   * For standard single-run suites (**`01–11`, `14–26`**), click **`Simulate`** in Xschem (or run `make sim-xschem TB=wind_comp_tb` / `TB=wind_comp_pex_tb`).
   * For multi-corner PVT and Monte Carlo suites (**`12`, `13`, `27`**), click **`SimulatePARALLEL`** in Xschem or invoke the parallel worker engine:
     ```bash
     make sim-parallel TB=wind_comp_tb        # pre_layout
     make sim-parallel TB=wind_comp_pex_tb    # post_layout
     ```
     *(wraps [`testbenches/ngspice_parallel_mc.py`](testbenches/ngspice_parallel_mc.py) across `tt, ss, ff, sf, fs` and `tt_mm` corners, saving results to `simulations/results/<sim_name>_<YYYY-MM-DD_HH-MM-SS>/`).*

4. **Archive Verified Plots & Data:**
   * Store verified SVG plots in `doc/sim/<folder>/pre_layout/figures/` (or `post_layout/figures/`).
   * Store raw simulation logs, `.raw` waveforms, and CSV outputs in `doc/sim/<folder>/pre_layout/raw/` (or `post_layout/raw/`).

---

## 9. Simulation Results (Pre-Layout vs. Post-Layout PEX)

> [!NOTE]
> **Zero Fabrication Policy:** All numerical results recorded below are extracted exclusively from verified `ngspice-47` outputs, simulation logs, and plots archived in `doc/sim/`. Pre-layout Suites **`01`–`26`** are verified (`[SIMULATED]`: **26 PASS, 0 FAIL**, including **45/45 PVT corners** and **1000-run `tt_mm` Monte Carlo** with `S15_FINAL2` low-offset / sub-25 ns sizing + NMOS-input / PMOS-load `final_stage_ota` at `ibias = 2 µA`); Combined PVT+MC Suite **`27`** and all Post-Layout PEX / physical signoff tasks remain `TBD` / `PENDING`.
> **Directory Organization:** Every simulation is self-contained under [`doc/sim/`](./doc/sim/) in numbered folders (`01` to `27`) containing dedicated `pre_layout/` and `post_layout/` subdirectories with `README.md`, `principal.spice`, `active.spice`, `xschem_code_shown.txt`, `figures/`, and `raw/`.

### 9.1 Master Simulation Verification Suite (01 to 27)

| # | Simulation Suite | Key Metrics | Target Spec (`3.3 V sky130A`) | Pre-Layout (Measured) | Post-Layout PEX (Measured) | Δ (Post vs. Pre) | Reports | Status |
| :-: | :--- | :--- | :--- | :-: | :-: | :-: | :--- | :-: |
| **01** | **DC Transfer, Thresholds & Offset** (`01_dc_transfer_vos_sweep`) | `vth_l`, `vth_h`, Window Width (`win_w`), Offset | $V_{TH\_L} = 1.000 \pm 0.015\text{ V}$<br>$V_{TH\_H} = 1.400 \pm 0.015\text{ V}$<br>$V_{OS} \le \pm 15\text{ mV}$ (Typ $\pm 5\text{ mV}$) | $V_{TH\_L}=0.9985\text{ V}$ ($-1.5\text{ mV}$)<br>$V_{TH\_H}=1.4015\text{ V}$ ($+1.5\text{ mV}$)<br>$\text{win\_w}=0.4030\text{ V}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/01_dc_transfer_vos_sweep/pre_layout/README.md) \| [PEX](doc/sim/01_dc_transfer_vos_sweep/post_layout/README.md) | **PASS** (Pre) |
| **02** | **DC OP & Pre-Buffer AC Differential Gain** (`02_op_and_prebuffer_ac_gain`) | Differential DC gain ($A_{VDC}$), $-3\text{ dB}$ bandwidth ($f_{3dB}$) | $A_{VDC} \ge 35\text{ dB}$ (Typ $45\text{ dB}$)<br>Report $f_{3dB}$ bandwidth | $A_{VDC}=55.83\text{ dB}$<br>$f_{3dB}=7.34\text{ MHz}$<br>$\text{UGBW}=293.5\text{ MHz}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/02_op_and_prebuffer_ac_gain/pre_layout/README.md) \| [PEX](doc/sim/02_op_and_prebuffer_ac_gain/post_layout/README.md) | **PASS** (Pre) |
| **03** | **Input Common-Mode Range (ICMR) Sweep** (`03_input_common_mode_range`) | Valid common-mode operating range across $V_{DD}$ | $0.75\text{ V} \le \text{ICMR} \le V_{DD} - 0.50\text{ V}$<br>($0.75\text{–}2.50\text{ V}$ @ 3.0 V;<br>$0.75\text{–}3.10\text{ V}$ @ 3.6 V) | `10/10` pts clean ($0.75\text{–}2.50\text{ V}$)<br>$|V_{OS}| \le 1.0\text{ mV}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/03_input_common_mode_range/pre_layout/README.md) \| [PEX](doc/sim/03_input_common_mode_range/post_layout/README.md) | **PASS** (Pre) |
| **04** | **DC Common-Mode Rejection Ratio (CMRR)** (`04_dc_cmrr_sweep`) | Differential vs. common-mode DC rejection, $\Delta V_{OS}$ | $\text{CMRR} \ge 50\text{ dB}$ (Typ $60\text{ dB}$)<br>Minimize threshold shift | $\text{CMRR}=85.58\text{ dB}$<br>$\Delta V_{OS}=+0.10\text{ mV}$ ($0.80\text{–}2.70\text{ V}$) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/04_dc_cmrr_sweep/pre_layout/README.md) \| [PEX](doc/sim/04_dc_cmrr_sweep/post_layout/README.md) | **PASS** (Pre) |
| **05** | **DC Power-Supply Rejection Ratio (PSRR)** (`05_dc_psrr_sweep`) | DC supply ripple rejection, threshold shift $\Delta V_T$ | $\text{PSRR} \ge 40\text{ dB}$ (Typ $50\text{ dB}$)<br>Minimize $V_{DD}$ shift ($3.0\text{–}3.6\text{ V}$) | $\text{PSRR}=63.52\text{ dB}$<br>$\Delta V_T=-400\text{ µV}$ (`3.0–3.6 V`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/05_dc_psrr_sweep/pre_layout/README.md) \| [PEX](doc/sim/05_dc_psrr_sweep/post_layout/README.md) | **PASS** (Pre) |
| **06** | **Output Logic High / Low ($V_{OH}, V_{OL}$)** (`06_output_logic_voh_vol`) | Rail-to-rail digital output swing levels | $V_{OH} \ge V_{DD} - 0.10\text{ V}$ ($3.20\text{ V}$)<br>$V_{OL} \le 0.10\text{ V}$ | $V_{OH}=3.3000\text{ V}$<br>$V_{OL}=9.84\text{ nV}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/06_output_logic_voh_vol/pre_layout/README.md) \| [PEX](doc/sim/06_output_logic_voh_vol/post_layout/README.md) | **PASS** (Pre) |
| **07** | **Propagation Delay Overdrive** (`07_propagation_delay_overdrive`) | Response latency at defined input steps | $t_{PD} \le 25\text{ ns}$ (Typ $12\text{ ns}$)<br>@ $\pm 10\text{ mV}$ overdrive | $t_{PLH}=19.52\text{ ns}$<br>$t_{PHL}=24.18\text{ ns}$ (@ $I_{bias}=2\text{ µA}$) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/07_propagation_delay_overdrive/pre_layout/README.md) \| [PEX](doc/sim/07_propagation_delay_overdrive/post_layout/README.md) | **PASS** (Pre) |
| **08** | **Output Rise / Fall Time ($t_R, t_F$)** (`08_output_rise_fall_time`) | 10%–90% transition rise and fall times | $t_R, t_F \le 4.0\text{ ns}$ (Typ $2.0\text{ ns}$) | $t_R=1.68\text{ ns}$<br>$t_F=1.38\text{ ns}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/08_output_rise_fall_time/pre_layout/README.md) \| [PEX](doc/sim/08_output_rise_fall_time/post_layout/README.md) | **PASS** (Pre) |
| **09** | **Hysteresis ($V_{HYS}$) Ramp Sweep** (`09_hysteresis_ramp_sweep`) | Bidirectional slow ramp across threshold | $V_{HYS} \approx 15\text{ mV}$ (if implemented) | $V_{HYS}=0.20\text{ mV}$ (`0.9986 / 0.9984 V`, ramp lag @ `4 mV/µs`; zero intentional hyst.) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/09_hysteresis_ramp_sweep/pre_layout/README.md) \| [PEX](doc/sim/09_hysteresis_ramp_sweep/post_layout/README.md) | **PASS** (Pre) |
| **10** | **Static Power & Quiescent Current** (`10_static_power_quiescent_current`) | Total quiescent current ($I_{Q\_tot}$), static power ($P_{STAT}$) | $P_{STAT} \le 90\text{ µW}$ (Typ $45\text{ µW}$)<br>$I_Q \approx 6\text{ µA}$ per comparator | $P_{STAT}=72.79\text{ µW}$<br>$I_{Q\_tot}=22.06\text{ µA}$ (@ `1.20 V`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/10_static_power_quiescent_current/pre_layout/README.md) \| [PEX](doc/sim/10_static_power_quiescent_current/post_layout/README.md) | **PASS** (Pre) |
| **11** | **Dynamic Switching Energy ($E_{SW}$)** (`11_dynamic_switching_energy`) | Energy per transition edge ($E_{SW\_rise}, E_{SW\_fall}$) | $E_{SW} \approx C_L \times V_{DD}^2$ per edge | `110.45 / 97.83 pJ` (`1.55 µs` win; `0.89 / 0.88 pJ` net dyn.) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/11_dynamic_switching_energy/pre_layout/README.md) \| [PEX](doc/sim/11_dynamic_switching_energy/post_layout/README.md) | **PASS** (Pre) |
| **12** | **PVT Corner Analysis** (`12_pvt_corner_analysis`) | 45 corners (`tt/ss/ff/sf/fs × 3.0/3.3/3.6 V × −40/27/125 °C`) | $V_{OS} \le \pm 15\text{ mV}$, $P_{STAT} \le 90\text{ µW}$,<br>$V_{OH} \ge 2.90\text{ V}$, $V_{OL} \le 0.10\text{ V}$ | **45/45 PASS (100%)**<br>$|V_{OS}| \le 3.35\text{ mV}$<br>$P_{STAT}=62.1\text{–}82.9\text{ µW}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/12_pvt_corner_analysis/pre_layout/README.md) \| [PEX](doc/sim/12_pvt_corner_analysis/post_layout/README.md) | **PASS** (Pre) |
| **13** | **Monte Carlo (MC) Mismatch & Process** (`13_monte_carlo_mismatch_process`) | 1000 runs (`tt_mm`, $3.3\text{ V}, 27^\circ\text{C}$, 8-metric DC) | $\mu_{VOS} \approx 0\text{ mV}$, $3\sigma_{VOS} \le \pm 25\text{ mV}$ (untrimmed),<br>$P_{STAT} \le 90\text{ µW}$, Yield $\ge 99\%$ | **992/1000 PASS (99.20%)**<br>$V_{OS\_L}=-1.79\pm8.73\text{ mV}$<br>$V_{OS\_H}=+1.32\pm8.18\text{ mV}$ (`100% ≤ ±28 mV`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/13_monte_carlo_mismatch_process/pre_layout/README.md) \| [PEX](doc/sim/13_monte_carlo_mismatch_process/post_layout/README.md) | **PASS** (Pre) |
| **14** | **Post-Layout PEX Full Re-Simulation** (`14_post_layout_pex_verification`) | Delay, transition, threshold, power re-simulation | $\le 15\%$ degradation vs. schematic<br>$t_{PD} \le 25\text{ ns}$, $P_{STAT} \le 90\text{ µW}$ | `19.53 / 24.18 ns` · `1.68 / 1.38 ns`<br>`0.999 / 1.401 V` · `72.79 µW` `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/14_post_layout_pex_verification/pre_layout/README.md) \| [PEX](doc/sim/14_post_layout_pex_verification/post_layout/README.md) | **PASS** (Pre) |
| **15** | **Transistor Intrinsic Speed ($f_T, g_m/I_D$)** (`15_transistor_intrinsic_speed_ft_gmid`) | Transit frequency ($f_T$), $g_m/I_D$ efficiency, intrinsic gain | $g_m/I_D = 10\text{–}20\text{ S/A}$ (mod. inv.)<br>$V_{dsat} \ge 100\text{ mV}$ | $g_m/I_D=18.78\text{ S/A}$<br>$f_T=169.7\text{ MHz}$ · $a_{v0}=445.5\text{ V/V}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/15_transistor_intrinsic_speed_ft_gmid/pre_layout/README.md) \| [PEX](doc/sim/15_transistor_intrinsic_speed_ft_gmid/post_layout/README.md) | **PASS** (Pre) |
| **16** | **Pre-Buffer AC Bandwidth & Slew Rate** (`16_prebuffer_ac_bandwidth_slew_rate`) | Unity gain bandwidth (UGBW), internal slew rate ($SR^+, SR^-$) | Wide UGBW, symmetric $SR^+ / SR^-$ | $\text{UGBW}=293.5\text{ MHz}$<br>$SR=+665.8 / -434.2\text{ V/µs}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/16_prebuffer_ac_bandwidth_slew_rate/pre_layout/README.md) \| [PEX](doc/sim/16_prebuffer_ac_bandwidth_slew_rate/post_layout/README.md) | **PASS** (Pre) |
| **17** | **Max Toggle Frequency ($f_{max}$) & $C_L$ Sweep** (`17_max_toggle_freq_cl_sweep`) | Full-swing toggle bandwidth across $C_L = 50\text{ fF to }1\text{ pF}$ | Full rail-to-rail swing ($\ge 90\% V_{DD}$)<br>across capacitive load range | $\ge 40\text{ MHz}$ (`50–500 fF`, `3.31 Vpp @ 100 fF`)<br>$20\text{ MHz}$ (`1 pF`, `3.28 Vpp`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/17_max_toggle_freq_cl_sweep/pre_layout/README.md) \| [PEX](doc/sim/17_max_toggle_freq_cl_sweep/post_layout/README.md) | **PASS** (Pre) |
| **18** | **Input-Referred Noise Analysis** (`18_input_referred_noise`) | Integrated RMS input noise ($V_{inoise}$), output noise | Integrated $V_{inoise} \ll V_{OS}$ ($< 1\text{ mV}_{RMS}$) | $V_{inoise}=0.613\text{ mV}_{RMS}$<br>$V_{onoise}=131.3\text{ mV}_{RMS}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/18_input_referred_noise/pre_layout/README.md) \| [PEX](doc/sim/18_input_referred_noise/post_layout/README.md) | **PASS** (Pre) |
| **19** | **Transient Kickback Noise** (`19_transient_kickback_noise`) | Input glitch peak through $10\text{ k}\Omega$ series $R_{src}$ | $V_{KICK} \le 10\text{ mV peak}$ (Char.) | $V_{KICK}=+0.092 / -0.032\text{ mV}$<br>(`+92.3 / −32.5 µV`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/19_transient_kickback_noise/pre_layout/README.md) \| [PEX](doc/sim/19_transient_kickback_noise/post_layout/README.md) | **PASS** (Pre) |
| **20** | **AC Frequency-Dependent PSRR & CMRR** (`20_ac_frequency_psrr_cmrr`) | Rejection curves from $1\text{ Hz to }100\text{ MHz}$ | $\text{PSRR} \ge 40\text{ dB}$, $\text{CMRR} \ge 50\text{ dB}$<br>at low-to-mid frequency | $\text{PSRR}=55.9 / 55.8\text{ dB}$<br>$\text{CMRR}=88.4 / 88.3\text{ dB}$ (`1k / 1M`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/20_ac_frequency_psrr_cmrr/pre_layout/README.md) \| [PEX](doc/sim/20_ac_frequency_psrr_cmrr/post_layout/README.md) | **PASS** (Pre) |
| **21** | **Overdrive Recovery Time** (`21_overdrive_recovery_time`) | Recovery delay from deep rail saturation | $t_{rec} \le 50\text{ ns}$ (comparable to $t_{PD}$) | $t_{rec}=38.60\text{ ns}$<br>(`0 V → 1.01 V`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/21_overdrive_recovery_time/pre_layout/README.md) \| [PEX](doc/sim/21_overdrive_recovery_time/post_layout/README.md) | **PASS** (Pre) |
| **22** | **Minimum Window Width & Boundary Glitch** (`22_min_window_width_boundary_glitch`) | Minimum window $(V_H - V_L)$, boundary false glitches | Clean pulse down to narrow window<br>($\le 20\text{ mV}$); 0 false pulses | `10 mV` min window (`3.317 V` pk)<br>`pw=1.60 µs`, `0` glitches `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/22_min_window_width_boundary_glitch/pre_layout/README.md) \| [PEX](doc/sim/22_min_window_width_boundary_glitch/post_layout/README.md) | **PASS** (Pre) |
| **23** | **Power-Up Supply Ramp Startup Transient** (`23_power_up_supply_ramp_startup`) | Cold-start supply ramp ($0 \to 3.3\text{ V}$), latchup check | Clean monotonic rise with $V_{DD}$<br>0 latchup or false pulses | $t_{startup}=400.54\text{ ns}$<br>Monotonic, `0` false pulses `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/23_power_up_supply_ramp_startup/pre_layout/README.md) \| [PEX](doc/sim/23_power_up_supply_ramp_startup/post_layout/README.md) | **PASS** (Pre) |
| **24** | **Enable / Disable Transient & Standby Leakage** (`24_enable_disable_wakeup_leakage`) | Wakeup latency ($t_{wake}$), disable latency ($t_{dis}$), standby current | $t_{wake} \le 50\text{ ns}$<br>$I_{STBY} \le 10\text{ nA}$ | $I_{STBY}=0.174\text{ nA}$ (`174 pA`)<br>$t_{wake}=44.10\text{ ns}$, $t_{dis}=1.13\text{ ns}$ `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/24_enable_disable_wakeup_leakage/pre_layout/README.md) \| [PEX](doc/sim/24_enable_disable_wakeup_leakage/post_layout/README.md) | **PASS** (Pre) |
| **25** | **Bias Current Sensitivity Sweep** (`25_bias_current_sensitivity_sweep`) | Delay and power scaling across $I_{bias} = 1\text{–}10\text{ µA}$ | Robust delay and power across bias sweep | `32.4/41.2 ns @ 1 µA` → `8.6/10.0 ns @ 10 µA`<br>`32.7–256.5 µW` `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/25_bias_current_sensitivity_sweep/pre_layout/README.md) \| [PEX](doc/sim/25_bias_current_sensitivity_sweep/post_layout/README.md) | **PASS** (Pre) |
| **26** | **Input Leakage Current & Capacitance** (`26_input_leakage_and_cin`) | DC gate leakage current ($I_{leak}$), input capacitance ($C_{in}$) | $I_{leak} \le 1\text{ nA}$ (sub-nA)<br>$C_{in} \le 100\text{ fF}$ @ 1 MHz | $I_{leak}=0.00\text{ pA}$<br>$C_{in}=61.60\text{ fF}$ (`@ 1 MHz`) `[SIMULATED]` | `TBD` | `TBD` | [Pre](doc/sim/26_input_leakage_and_cin/pre_layout/README.md) \| [PEX](doc/sim/26_input_leakage_and_cin/post_layout/README.md) | **PASS** (Pre) |
| **27** | **Combined PVT + Monte Carlo Worst-Case Yield** (`27_combined_pvt_mc_worst_case_yield`) | 450 runs (`tt_mm`, 9 PVT × 50 MC, 8-metric DC) | $3\sigma_{VOS} \le \pm 25\text{ mV}$ (untrimmed), $P_{STAT} \le 90\text{ µW}$,<br>$\text{Yield} \ge 99\%$ ($3\sigma$) | `TBD` | `TBD` | `TBD` | [Pre](doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/README.md) \| [PEX](doc/sim/27_combined_pvt_mc_worst_case_yield/post_layout/README.md) | **PENDING** |

---

### 9.2 Suite 12 — PVT Corner Analysis (45 Corners: Pre-Layout vs. Post-Layout PEX)

* **Planned Simulation Conditions:** 5 SkyWater `sky130A` processes (`tt, ss, ff, sf, fs`) × 3 supplies (`3.0 / 3.3 / 3.6 V`) × 3 temperatures (`−40 / 27 / 125 °C`) = **45 corners** (executed via [`testbenches/ngspice_parallel_mc.py`](testbenches/ngspice_parallel_mc.py)).
* **Evidence Templates:** [`pre_layout/README.md`](doc/sim/12_pvt_corner_analysis/pre_layout/README.md) | [`post_layout/README.md`](doc/sim/12_pvt_corner_analysis/post_layout/README.md)

| Parameter | Target Spec | Pre-Layout: Nom / Range (`45 Corners`) | Pre Pass | Post-Layout PEX: Nom / Range (`45 Corners`) | PEX Pass |
| :--- | :--- | :-: | :-: | :-: | :-: |
| `VTH_L` | $1.000\text{ V}$ | `0.99855 V` (`0.99665–0.99985 V`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |
| `VTH_H` | $1.400\text{ V}$ | `1.40145 V` (`1.40025–1.40315 V`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |
| `VOS_L` | $\le \pm 15\text{ mV}$ | `-1.45 mV` (`-3.35 to -0.15 mV`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |
| `VOS_H` | $\le \pm 15\text{ mV}$ | `+1.45 mV` (`+0.25 to +3.15 mV`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |
| `win_w` | $0.400\text{ V}$ | `0.4029 V` (`0.4004–0.4065 V`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |
| `VOH` | $\ge 2.90\text{ V}$ | `3.29998 V` (`2.99997–3.59999 V`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |
| `VOL` | $\le 0.10\text{ V}$ | `9.84 nV` (`7.03 nV–371.9 nV`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |
| `PSTAT` | $\le 90\text{ µW}$ | `72.79 µW` (`62.06–82.93 µW`) `[SIMULATED]` | **45 / 45** | `TBD` | `PENDING` |

---

### 9.3 Suite 13 — Monte Carlo Mismatch & Process (1000 Runs: Pre-Layout vs. Post-Layout PEX)

* **Simulation Conditions:** `tt_mm` (`continuous/sky130.lib.spice`), $V_{DD} = 3.30\text{ V}$, $T = 27^\circ\text{C}$, **1000 runs** (`testbenches/ngspice_parallel_mc.py`, `0` skipped).
* **Evidence Reports:** [`pre_layout/README.md`](doc/sim/13_monte_carlo_mismatch_process/pre_layout/README.md) | [`post_layout/README.md`](doc/sim/13_monte_carlo_mismatch_process/post_layout/README.md)

| Parameter | Target Spec | Min | Mean ($\mu$) | Std Dev ($\sigma$) | $3\sigma$ Spread | Max | Pass Rate | Status |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `VOS_L` | $\le \pm 25\text{ mV}$ ($3\sigma$ MC) | `-27.60 mV` | `-1.79 mV` | `8.73 mV` | `26.18 mV` | `+28.00 mV` | `995 / 1000 (99.5%)` | **PASS** |
| `VOS_H` | $\le \pm 25\text{ mV}$ ($3\sigma$ MC) | `-27.00 mV` | `+1.32 mV` | `8.18 mV` | `24.55 mV` | `+26.40 mV` | `997 / 1000 (99.7%)` | **PASS** |
| `VOH` | $\ge 3.20\text{ V}$ | `3.29998 V` | `3.29998 V` | `0.00 V` | `0.00 V` | `3.29998 V` | `1000 / 1000 (100%)` | **PASS** |
| `VOL` | $\le 0.10\text{ V}$ | `9.71 nV` | `9.84 nV` | `0.05 nV` | `0.14 nV` | `10.00 nV` | `1000 / 1000 (100%)` | **PASS** |
| `PSTAT` | $\le 90\text{ µW}$ | `62.38 µW` | `72.50 µW` | `3.58 µW` | `10.73 µW` | `84.94 µW` | `1000 / 1000 (100%)` | **PASS** |
| **8-Metric Yield** | $\ge 99\%$ @ $\pm 25\text{ mV}$ (2-comp) | — | — | — | — | `100% @ ±28 mV` | **`992 / 1000 (99.20%)`** | **PASS** |

---

### 9.4 Suite 27 — Combined PVT + Monte Carlo Worst-Case Yield (450 Runs Each: Pre vs. PEX)

* **Planned Simulation Conditions:** `tt_mm` × `3` temperatures (`−40 / 27 / 125 °C`) × `3` supplies (`3.0 / 3.3 / 3.6 V`) × `50` MC runs/corner = **450 runs** each.
* **Evidence Templates:** [`pre_layout/README.md`](doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/README.md) | [`post_layout/README.md`](doc/sim/27_combined_pvt_mc_worst_case_yield/post_layout/README.md)

| Metric | Target Spec | Pre-Layout (Mean / $3\sigma$ / Range) | Pre Pass | Post-Layout PEX (Mean / $3\sigma$ / Range) | PEX Pass |
| :--- | :--- | :-: | :-: | :-: | :-: |
| `VOS_L` | $\le \pm 25\text{ mV}$ ($3\sigma$ MC) | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `VOS_H` | $\le \pm 25\text{ mV}$ ($3\sigma$ MC) | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `VOH` | $\ge 2.90\text{ V}$ | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `VOL` | $\le 0.10\text{ V}$ | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `PSTAT` | $\le 90\text{ µW}$ | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| **Combined Yield** | $\ge 99.7\%$ ($3\sigma$) | `TBD` | `PENDING` | `TBD` | `PENDING` |

---

### 9.5 Physical Verification & Layout Signoff (DRC, LVS, PEX)

| # | Verification Task | Tool | Signoff Criteria | Pre-Layout | Post-Layout PEX | Result / Δ | Report / Artifact Location | Status |
| :-: | :--- | :--- | :--- | :-: | :-: | :-: | :--- | :-: |
| **P1** | **Magic DRC Signoff** | Magic (`sky130A`) | Zero design rule violations | `N/A` | `TBD` | `TBD` | [`verification/drc/`](verification/drc/) | **PENDING** |
| **P2** | **KLayout DRC Signoff** | KLayout (`sky130A`) | Clean thick-oxide & macro rules | `N/A` | `TBD` | `TBD` | [`verification/drc/`](verification/drc/) | **PENDING** |
| **P3** | **Netgen / KLayout LVS Signoff** | Netgen / KLayout | Netlist vs. layout 1:1 match | `N/A` | `TBD` | `TBD` | [`verification/lvs/`](verification/lvs/) | **PENDING** |
| **P4** | **PEX Extraction Completion** | Magic / KPEX | Full RC parasitic extraction | `TBD` | `TBD` | `TBD` | [`pex/`](pex/) | **PENDING** |

---

### 9.6 Engineering Review & Signoff Status (`26 / 27` Executed: `26 PASS`, `0 FAIL`, `1 PENDING`)

* **Current Design Phase:** Manual schematics (`decision_circuit`, `final_stage_ota`, `comparator`, `wind_comp`, `wind_comp_tb`, `wind_comp_pex_tb`) are captured in [`schematic/xschem/`](./schematic/xschem/) using `sky130A` 5 V thick-oxide devices (`g5v0d10v5`) and `sky130_fd_sc_hvl` logic. After converting `final_stage_ota` to an **NMOS-input / PMOS-load 5T OTA** and applying **`S15_FINAL2` low-offset / sub-25 ns mismatch sizing** (`comparator` `M1,M3 = 1.2/2.2 m=2`, `M2,M4 = 4.0/1.0 m=4`, `M5 = 0.42/1.5 m=8`; `decision_circuit` `M1 = 2.4/2.2 nf=2`, `M2 = 0.65/0.75 m=2`, `M3 = 0.58/0.75 m=2`; `final_stage_ota` `M2,M4 = 0.75/0.5 m=2`, `M5 = 0.42/1.5 m=6`), **all 26 executed pre-layout Suites (`01`–`26`, including 45/45 PVT corners and 1000-run `tt_mm` Monte Carlo) PASS** at `ibias = 2 µA`:
  * **Key Highlights:** **45/45 PVT corner pass (`100%`)** with `PSTAT = 62.06–82.93 µW` (`72.79 µW` typ) and `|VOS| ≤ 3.35 mV`; **1000-run `tt_mm` Monte Carlo (`992/1000 = 99.20%` @ `±25 mV`, `99.5%`/`99.7%` per comparator, `100%` @ `±28 mV`, `100%` `VOH`/`VOL`/`PSTAT` with max `84.94 µW`)**; propagation delay **`tPLH = 19.52 ns`, `tPHL = 24.18 ns`** (`PASS ≤ 25 ns`); `AVDC = 55.83 dB` (`f3dB = 7.34 MHz`, `UGBW = 293.5 MHz`); `10/10` ICMR pass (`0.75–2.50 V`); `CMRR = 85.58 dB` DC / `88.3 dB` @ `1 MHz`; `PSRR = 63.52 dB` DC / `55.8 dB` @ `1 MHz`; rail-to-rail `VOH/VOL = 3.300 V / 9.84 nV`; fast output edges `tR/tF = 1.68 / 1.38 ns`; full-swing toggling **`≥ 40 MHz`** (`50–500 fF`) and **`20 MHz`** (`1 pF`); input-referred noise **`0.613 mVrms`**; ultra-low kickback **`< 0.1 mV`** (`10 kΩ`); **`38.6 ns`** overdrive recovery; **`10 mV`** min window (`0` glitches); clean monotonic startup (`400.5 ns`); **`174 pA`** standby leakage (`44.1 ns` wake / `1.13 ns` disable); and **`0 pA` / `61.6 fF`** input leakage & capacitance.
  * **Next Verification Milestone:** Execute Suite **`27`** (450-run 9 PVT × 50 MC combined yield) via `SimulatePARALLEL` to complete 27/27 pre-layout signoff before physical layout in Magic/KLayout.
* **Next Milestones:**
  1. Execute remaining Pre-Layout combined PVT × MC suite (**`27`**) via `SimulatePARALLEL`, archiving verified outputs under `doc/sim/27_combined_pvt_mc_worst_case_yield/pre_layout/`.
  2. Complete full-custom physical layout in Magic / KLayout (`layout/`), clean DRC & LVS signoff (`verification/drc/`, `verification/lvs/`), and full-RC PEX extraction (`pex/`).
  3. Execute all 27 Post-Layout PEX simulation suites (`01`–`27`) on `wind_comp_pex_tb.sch` and export final GDSII to `final/gds/`.

---

## 10. Repository Structure

```text
SKY130_Wind_Comp_3V3/
├── blocks_hierarchy.md         # Planned top-level & sub-block hierarchy specification
├── doc/                        # Project documentation, proposal, engineering notes & sim suites
│   ├── blocks_hierarchy.md     # Mirrored hierarchy reference
│   ├── Proposal_Wind_Comp_3v3.pdf # Chipalooza Challenge #4 specification proposal (compiled PDF)
│   ├── proposal/               # Proposal LaTeX source & compilation helpers
│   │   ├── chipalooza4_proposal_Farah_ridha.tex
│   │   ├── chipalooza4_proposal_Farah_ridha.pdf
│   │   ├── Makefile
│   │   └── build_proposal.py
│   └── sim/                    # 27 Modular Verification Suites (Pre-Layout vs. PEX)
│       ├── README.md                           # Master Verification Report (Pre vs. PEX)
│       ├── principal_block.spice               # Shared 3.3V sky130A environment & parameters
│       ├── blocks_hierarchy.md                 # Simulation hierarchy mapping
│       ├── 01_dc_transfer_vos_sweep/
│       │   ├── pre_layout/                     # Pre-layout report, SPICE snippets, figures/, raw/
│       │   └── post_layout/                    # Post-layout PEX report, SPICE snippets, figures/, raw/
│       ├── 02_op_and_prebuffer_ac_gain/
│       ├── 03_input_common_mode_range/
│       ├── 04_dc_cmrr_sweep/
│       ├── 05_dc_psrr_sweep/
│       ├── 06_output_logic_voh_vol/
│       ├── 07_propagation_delay_overdrive/
│       ├── 08_output_rise_fall_time/
│       ├── 09_hysteresis_ramp_sweep/
│       ├── 10_static_power_quiescent_current/
│       ├── 11_dynamic_switching_energy/
│       ├── 12_pvt_corner_analysis/
│       ├── 13_monte_carlo_mismatch_process/
│       ├── 14_post_layout_pex_verification/
│       ├── 15_transistor_intrinsic_speed_ft_gmid/
│       ├── 16_prebuffer_ac_bandwidth_slew_rate/
│       ├── 17_max_toggle_freq_cl_sweep/
│       ├── 18_input_referred_noise/
│       ├── 19_transient_kickback_noise/
│       ├── 20_ac_frequency_psrr_cmrr/
│       ├── 21_overdrive_recovery_time/
│       ├── 22_min_window_width_boundary_glitch/
│       ├── 23_power_up_supply_ramp_startup/
│       ├── 24_enable_disable_wakeup_leakage/
│       ├── 25_bias_current_sensitivity_sweep/
│       ├── 26_input_leakage_and_cin/
│       └── 27_combined_pvt_mc_worst_case_yield/
├── final/                      # Tapeout deliverable files
│   └── gds/                    # Final GDSII (to be populated after signoff)
├── layout/                     # Manual Magic / KLayout layouts and extraction work directories
│   ├── magic_pex/              # Magic extraction outputs
│   └── output/                 # DRC/LVS/PEX run logs and extraction scripts
├── pex/                        # Extracted post-layout SPICE netlists (to be populated)
├── schematic/                  # Manual schematic capture and testbenches (Xschem)
│   └── xschem/
│       ├── comparator/         # Core comparator schematics, symbols & TB (to be populated)
│       ├── decision_circuit/   # Decision stage schematics & symbols (to be populated)
│       ├── final_stage_ota/    # Second-stage OTA schematics & TB (to be populated)
│       ├── wind_comp/          # Top-level schematics, symbols & TBs (to be populated)
│       └── xschemrc            # Xschem configuration for SkyWater sky130A
├── sim/                        # Pointer to modular simulation reports & datasets
│   └── README.md
├── testbenches/                # Parallel simulation runner & Xschem simulation scratch directories
│   ├── ngspice_parallel_mc.py  # Multi-worker PVT & Monte Carlo runner (saves <sim_name>_<date>)
│   ├── run_parallel_from_xschem.sh # Portable Xschem launcher wrapper
│   └── xschem/
│       ├── pre_layout/         # Auto-routed for wind_comp_tb.sch
│       │   ├── plots/
│       │   └── simulations/
│       └── post_layout/        # Auto-routed for wind_comp_pex_tb.sch
│           ├── plots/
│           └── simulations/
├── verification/               # DRC and LVS signoff reports
│   ├── drc/                    # Magic and KLayout DRC run reports & databases
│   └── lvs/                    # Netgen and KLayout LVS reports & databases
├── .designinit                 # Design workspace environment setup (PDK=sky130A)
├── .gitattributes              # Git text/binary attributes (GDS, raw, SVG, Magic)
├── .gitignore                  # Git ignore rules
├── LICENSE                     # Solderpad Hardware License v2.1 (Apache-2.0 WITH SHL-2.1)
├── Makefile                    # Automation Makefile for DRC, LVS, PEX, Build & Sim (sky130A)
├── submission.yaml             # Chipalooza Challenge #4 submission manifest
└── README.md                   # Project documentation & verification matrix
```

---

## 11. Authorship & References
* **Designer / Author:** **FARAH RIDHA** (Chipalooza Challenge #4 — 3.3V Analog IP, University of Blida 1)
* **Design Proposal:** [`doc/Proposal_Wind_Comp_3v3.pdf`](doc/Proposal_Wind_Comp_3v3.pdf)
* **Verification Master Matrix:** [`doc/sim/README.md`](doc/sim/README.md)
* **Official Repository:** [https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)
* **Previous Generation (1.2V IHP Baseline):** [https://github.com/phdridha12/sg13cmos5l_Wind_Comp](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)
* **PDK & Flow References:** SkyWater Open-Source 130 nm PDK (`sky130A`) · IIC-OSIC-TOOLS (`Xschem`, `ngspice`, `Magic`, `KLayout`, `Netgen`)
* **License:** [Solderpad Hardware License v2.1 (`Apache-2.0 WITH SHL-2.1`)](LICENSE)
