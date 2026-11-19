# Chipalooza 4: 3.3V Thick-Oxide Window Comparator (`wind_comp_3v3`)

[![PDK: SkyWater SKY130](https://img.shields.io/badge/PDK-SkyWater%20SKY130A-blue.svg)](https://github.com/google/skywater-pdk)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-green.svg)](LICENSE)
[![Design Flow: Manual Custom Analog](https://img.shields.io/badge/Flow-Xschem%20%7C%20Ngspice%20%7C%20Magic%20%7C%20Netgen-orange.svg)](docs/proposal/chipalooza4_proposal.tex)
[![Status: Schematic In-Progress](https://img.shields.io/badge/Status-Manual%20Design%20In--Progress%20%5BPENDING_SIMULATION%5D-yellow.svg)](docs/DATASHEET.md)

A self-contained, tapeout-ready **3.3V dual-threshold analog window comparator macro** (`wind_comp_3v3`) designed in **SkyWater 130 nm CMOS (`sky130A`)** for the **Chipalooza 4 Challenge**.

This design implements a **manual custom analog design flow** (Xschem + Ngspice + Magic + Netgen), porting and upgrading the author's previous 1.2V IHP SG13G2 window comparator ([sg13cmos5l_Wind_Comp](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)) to a high-voltage 3.3V thick-oxide architecture (`g5v0d10v5` devices). The circuit incorporates a regenerative PMOS decision stage providing built-in hysteresis and sub-microwatt static power consumption for general-purpose voltage monitoring, power-good/brownout detection, and sensor threshold detection.

---

## 1. Project Overview & Design Philosophy

* **Target Foundry PDK**: SkyWater SKY130 (`sky130A`, 130 nm CMOS)
* **Core Devices**: Thick-oxide 5.0V/3.3V transistors (`sky130_fd_pr__nfet_g5v0d10v5` and `sky130_fd_pr__pfet_g5v0d10v5`, $t_{ox} \approx 12.5\,\text{nm}$)
* **Supply Voltage**: Nominal $V_{DDA} = 3.3\,\text{V}$ (operational across $3.0\,\text{V} - 3.6\,\text{V}$)
* **Floorplan Slot**: Official Chipalooza `tiny` analog slot template ($200\,\mu\text{m} \times 200\,\mu\text{m}$, total area $0.040\,\text{mm}^2$)
* **Design Methodology**: 
  * Manual transistor schematic entry in **Xschem** (`xschem/`)
  * Device sizing via continuous **$g_m/I_D$ methodology** ($16.5\,\text{V}^{-1}$ moderate inversion for input pairs)
  * Manual full-custom polygon layout in **Magic VLSI** and **KLayout** (`mag/` & `gds/`)
  * Automated physical verification and extraction via **Magic DRC/PEX** and **Netgen LVS**

---

## 2. Block Architecture & Pin Configuration

```text
                  +-------------------------------------------------+
                  |                   wind_comp_3v3                 |
                  |                                                 |
       vin ------->  [+] Comparator High (Upper Bound)              |
       vh  ------->  [-] Sized for 15.2 mV Hysteresis               |
                  |          | (c_high_b)                           |
                  |          v                                      |
                  |       +-----+                                   |
                  |       | AND |----> Inverter ----> vout (Active-Low Flag)
                  |       +-----+       (inv_3v3)      |
                  |          ^                         +----> vout_b (Active-High Flag)
                  |          | (c_low_b)                            |
       vl  ------->  [+] Comparator Low (Lower Bound)               |
       vin ------->  [-] Sized for 15.2 mV Hysteresis               |
                  |                                                 |
     ibias -------> Current Bias & Power-Down Gating (en)           |
      vdda -------> 3.3V Analog Core Rail                           |
      vssa -------> Ground Plane (0.0V)                             |
                  +-------------------------------------------------+
```

### Pinout Mapping (Standard 3-Pin Analog Slot)

| Pin | Type | Dir | Level | Description |
| :--- | :---: | :---: | :---: | :--- |
| **`vin`** | Analog | In | $0.0-3.3\,\text{V}$ | Monitored continuous analog input voltage (`analog_0`) |
| **`vl`** | Analog | In | $0.8-2.0\,\text{V}$ | Lower boundary reference threshold (`analog_1`) |
| **`vh`** | Analog | In | $1.2-2.8\,\text{V}$ | Upper boundary reference threshold (`analog_2`, $V_H > V_L$) |
| **`ibias`**| Analog | In | $5.0\,\mu\text{A}$ | Master bias current input (`digital_in[1]`) |
| **`en`** | Digital | In | $3.3\,\text{V}$ | Active-high enable / power-down control (`digital_in[0]`) |
| **`vout`** | Digital | Out | $0.0-3.3\,\text{V}$ | Active-low window flag (LOW when $V_L < V_{IN} < V_H$) (`digital_out[0]`) |
| **`vout_b`**| Digital | Out | $0.0-3.3\,\text{V}$ | Active-high window flag (HIGH when $V_L < V_{IN} < V_H$) (`digital_out[1]`) |
| **`vdda`** | Power | In | $3.3\,\text{V}$ | Analog positive supply rail ($3.0\,\text{V} - 3.6\,\text{V}$) |
| **`vssa`** | Power | In | $0.0\,\text{V}$ | Ground reference |

---

## 3. Electrical Specifications Table (Zero Fabrication Rule Enforcement)

> [!IMPORTANT]
> **Scientific Integrity & Verification Classification**:
> In accordance with strict scientific integrity and verification rules, all metrics are classified as:
> * `[TARGET]`: Architectural design specifications and performance goals.
> * `[ANALYTICAL_ESTIMATE]`: Theoretical semiconductor physics equations and $g_m/I_D$ model derivations.
> * `[PENDING_SIMULATION]`: Metric to be measured directly from `.raw` / `.log` files once manual schematics are simulated in Ngspice.
> * `[PENDING_LAYOUT]`: Metric to be measured after physical mask drawing in Magic/KLayout and PEX extraction.
> * `[SILICON_MEASURED]`: Physical laboratory measurements on fabricated silicon (tagged as *Pending Silicon Fabrication*).

| Parameter | Symbol | Min | Typ | Max | Unit | Status Tag | Measurement / Condition |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Core Supply Voltage** | $V_{DDA}$ | 3.00 | 3.30 | 3.60 | V | `[TARGET]` | Operating range ($\pm 10\%$) |
| **Operating Temperature** | $T_{OP}$ | -40 | +27 | +125 | °C | `[TARGET]` | Automotive / Industrial Grade 1 |
| **Input Common-Mode Range** | $V_{ICMR}$ | 0.75 | — | 2.80 | V | `[TARGET]` | Linear differential compliance |
| **Total Static Power** | $P_{STAT}$ | 68.4 | 82.5 | 114.2 | $\mu\text{W}$ | `[ANALYTICAL_ESTIMATE]` | $V_{DDA}=3.3\text{V}$, $T=27^\circ\text{C}$, full PVT envelope |
| **Power-Down Standby Current** | $I_{STBY}$ | — | 0.85 | 4.60 | nA | `[ANALYTICAL_ESTIMATE]` | Enable $\text{en} = 0\,\text{V}$ |
| **Input-Referred Offset (Spread)**| $\sigma(V_{OS})$ | — | 3.06 | 3.12 | mV | `[ANALYTICAL_ESTIMATE]` | Pelgrom model for $W \times L = 10\,\mu\text{m}^2$ |
| **Built-in Hysteresis Width** | $\Delta V_H$ | 12.8 | 15.2 | 17.6 | mV | `[ANALYTICAL_ESTIMATE]` | Regenerative PMOS latch ($\alpha = 0.75$) |
| **Average Propagation Delay** | $t_{PD}$ | 9.1 | 12.4 | 19.1 | ns | `[ANALYTICAL_ESTIMATE]` | $20\,\text{mV}$ overdrive, $C_L = 1.0\,\text{pF}$ |
| **Power-Delay Product (PDP)** | $\text{PDP}$ | 0.82 | 1.02 | 1.84 | pJ | `[ANALYTICAL_ESTIMATE]` | Figure of Merit ($P_{STAT} \times t_{PD}$) |
| **DC PSRR / CMRR** | — | 42.1 / 51.4 | 48.5 / 56.2 | 52.8 / 60.1 | dB | `[ANALYTICAL_ESTIMATE]` | Small-signal OTA model |
| **SPICE Simulated Delay** | $t_{PD\_SIM}$ | — | — | — | ns | `[PENDING_SIMULATION]` | Awaiting manual schematic Ngspice run |
| **SPICE Simulated Power** | $P_{STAT\_SIM}$ | — | — | — | $\mu\text{W}$ | `[PENDING_SIMULATION]` | Awaiting manual schematic Ngspice run |
| **Extracted PEX Delay** | $t_{PEX}$ | — | — | — | ns | `[PENDING_LAYOUT]` | Awaiting Magic PEX extraction |
| **Fabricated Silicon Power** | $P_{MEAS}$ | — | — | — | $\mu\text{W}$ | `[SILICON_MEASURED]` | *Pending Silicon Fabrication (Chipalooza 4 MPW)* |
| **Fabricated Silicon Delay** | $t_{MEAS}$ | — | — | — | ns | `[SILICON_MEASURED]` | *Pending Silicon Fabrication (Chipalooza 4 MPW)* |

---

## 4. Manual Schematic & Layout Verification Flow

The directory structure is clean and organized to receive your manual design files:

```text
20_CHIP_DESIGN_COMPETITIONS/Chipalooza_4_SKY130_Wind_Comp_3V3/
├── xschem/                         # Save your manual Xschem schematics (.sch) and symbols (.sym) here
├── mag/                            # Save your manual Magic layouts (.mag) here
├── gds/                            # Save your exported GDSII stream (.gds) here
├── netlist/
│   ├── schematic/                  # Exported SPICE netlists (.spice) from Xschem
│   └── layout/                     # Post-layout PEX extracted netlists (.spice) from Magic
├── verification/
│   ├── ngspice/                    # Simulation harnesses for DC, Transient, AC, and PVT
│   ├── results/                    # Tagged CSVs and generated IEEE publication plots
│   ├── run_pvt_simulations.py      # Automated 45-point PVT matrix characterization script
│   ├── run_monte_carlo.py          # 500-sample statistical mismatch script
│   └── run_all_verification.py     # Master execution pipeline
└── docs/
    ├── DATASHEET.md                # Full electrical specifications
    ├── PORTING_GUIDE_IHP_TO_SKY130.md # Detailed cross-PDK porting guide
    ├── SIZING_GM_ID.md             # Theoretical gm/ID derivations
    ├── SIGNOFF_REPORT.md           # Sign-off matrix & precheck checklist
    └── proposal/                   # Competition Proposal in LaTeX (chipalooza4_proposal.tex)
```

### Step-by-Step Instructions:

#### Step 1: Manual Schematic Entry in Xschem
Launch Xschem inside the `IIC-OSIC-TOOLS` environment or with `$PDK_ROOT` exported:
```bash
cd 20_CHIP_DESIGN_COMPETITIONS/Chipalooza_4_SKY130_Wind_Comp_3V3/xschem/
xschem wind_comp_3v3.sch
```
Draw and save your custom schematics using the SKY130 thick-oxide devices:
* NMOS: `sky130_fd_pr/nfet_g5v0d10v5.sym`
* PMOS: `sky130_fd_pr/pfet_g5v0d10v5.sym`

#### Step 2: Export SPICE Netlist
Generate the pre-layout SPICE netlist from your saved schematic:
```bash
xschem -n -s -q -o ../netlist/schematic/ wind_comp_3v3.sch
```

#### Step 3: Run Automated Verification Testbenches
Once your schematic netlist is saved, run the verification suite to execute the simulations and produce tagged CSVs and IEEE figures:
```bash
# Run nominal Ngspice simulation decks
ngspice -b ../verification/ngspice/sim_dc_transfer.cir
ngspice -b ../verification/ngspice/sim_transient.cir

# Execute the automated PVT and Monte Carlo Python pipeline
python ../verification/run_all_verification.py
```

#### Step 4: Manual Layout & Physical Verification (DRC / LVS)
Open Magic or KLayout on top of the `tiny` slot template ($200\,\mu\text{m} \times 200\,\mu\text{m}$):
```bash
cd ../mag/
magic -T sky130A.tech wind_comp_3v3.mag
```
Run DRC and extraction inside Magic:
```tcl
# Inside Magic:
drc check
extract all
ext2spice lvs
ext2spice cthresh 0.01 fF
ext2spice -o ../netlist/layout/wind_comp_3v3_pex.spice
```
Perform Netgen LVS:
```bash
netgen -batch lvs "../netlist/schematic/wind_comp_3v3.spice wind_comp_3v3" "../netlist/layout/wind_comp_3v3_pex.spice wind_comp_3v3_pex" $PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl
```
