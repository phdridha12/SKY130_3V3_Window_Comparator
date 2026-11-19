
# 3.3V Window Comparator (`WINDCOMP_3v3`)

[![PDK: SkyWater SKY130A](<https://img.shields.io/badge/PDK-SkyWater%20SKY130A-blue.svg>)](https://github.com/google/skywater-pdk)
[![Challenge: Chipalooza <span class=](<https://img.shields.io/badge/Challenge-Chipalooza%20%234-purple.svg>)#4#4&#34; /&gt;](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)
[![Flow: Xschem | ngspice | Magic | Netgen](<https://img.shields.io/badge/Flow-Xschem%20%7C%20ngspice%20%7C%20Magic%20%7C%20Netgen-orange.svg>)](docs/proposal/chipalooza4_proposal.tex)
[![Status: Planned / In-Progress](<https://img.shields.io/badge/Status-Planned%20%2F%20In--Progress-yellow.svg>)](#5-target-electrical-specifications)

A high-precision, low-power **3.3V dual-threshold window comparator** (`WINDCOMP_3v3`) to be designed in the open-source **SkyWater `Sky130A` (130 nm CMOS)** technology for the **Chipalooza Challenge #4** run.

This block will port and scale our validated $1.2\,\text{V}$ Chipalooza 2 window comparator architecture ([sg13cmos5l_Wind_Comp](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)) to a $3.3\,\text{V}$ analog IP block using 5V thick-oxide devices (`g5v0d10v5`).

---

## 1. Overview

* **IP Block Name:** Window Comparator
* **Abbreviation:** `WINDCOMP_3v3`
* **Category:** Analog IP (Open-source library block)
* **Target PDK:** SkyWater `Sky130A` (130 nm CMOS, 5V thick-oxide devices)
* **Toolchain / Design Flow:** Xschem, ngspice, Magic, KLayout, Netgen (`IIC-OSIC-TOOLS`)
* **Submission:** Chipalooza Challenge #4 — Open Circuit Design
* **Designer:** FARAH RIDHA
* **Repository:** [phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator](https://github.com/phdridha12/Chipalooza4_SKY130_3V3_Window_Comparator)

---

## 2. Definition

A window comparator is a dual-threshold voltage detector. It will compare a single input voltage (`VIN`) against two independent reference voltages (`VL` for the lower threshold and `VH` for the upper threshold) and assert a digital output flag (`OUT`) when the input lies strictly between the two thresholds (`VL < VIN < VH`).

---

## 3. Target Applications

* Battery over-voltage / under-voltage monitoring
* Power-good / brown-out detection in $3.3\,\text{V}$ SoC power management
* Sensor out-of-range flagging (analog level supervision)
* Simple threshold-based wake-up or alarm logic in mixed-signal chips

---

## 4. Pin List (I/O)

| Pin               | Direction |  Type  | Description                                                                      |
| :---------------- | :-------: | :-----: | :------------------------------------------------------------------------------- |
| **`VIN`** |   Input   | Analog | Signal to be monitored                                                           |
| **`VL`**  |   Input   | Analog | Lower threshold reference (external)                                             |
| **`VH`**  |   Input   | Analog | Upper threshold reference (external)                                             |
| **`EN`**  |   Input   | Digital | Enable control ($3.3\,\text{V}$ logic)                                         |
| **`VDD`** |   Power   | Supply | $3.3\,\text{V}$ core supply ($3.0\,\text{V}$ to $3.6\,\text{V}$)           |
| **`VSS`** |   Power   | Ground | $0\,\text{V}$ ground reference                                                 |
| **`OUT`** |  Output  | Digital | High ($3.3\,\text{V}$) when `VL < VIN < VH`; Low ($0\,\text{V}$) otherwise |

---

## 5. Target Electrical Specifications

> **Note:** All values listed below represent **target design specifications** for the upcoming $3.3\,\text{V}$ `Sky130A` implementation. Post-layout simulation (`[SIMULATED]`) and silicon (`[SILICON_MEASURED]`) results will be populated upon completion of schematic capture, verification, and physical layout.

| Parameter                                                 |      Symbol      |         Min         |   Typ   |        Max        |   Unit   |
| :-------------------------------------------------------- | :---------------: | :-----------------: | :-----: | :---------------: | :------: |
| **Supply voltage**                                  |      `VDD`      |        3.00        |  3.30  |       3.60       |  `V`  |
| **Operating temperature**                           |     `TEMP`     |         -40         |   27   |        125        | `°C` |
| **Input common-mode range**                         |     `ICMR`     |        0.75        |   —   |    `VDD-0.5`    |  `V`  |
| **Overall pre-buffer DC gain**                      |     `AVDC`     |         35         |   45   |        55        |  `dB`  |
| **Input-referred offset voltage ($3\sigma$)**     |      `VOS`      |         —         | `±5` |     `±15`     |  `mV`  |
| **Common-mode rejection ratio**                     |     `CMRR`     |         50         |   60   |        —        |  `dB`  |
| **Power-supply rejection ratio**                    |     `PSRR`     |         40         |   50   |        —        |  `dB`  |
| **Hysteresis (if implemented)**                     |     `VHYS`     |         —         |   15   |        —        |  `mV`  |
| **Propagation delay ($10\,\text{mV}$ overdrive)** |      `tPD`      |         —         |   12   |        25        |  `ns`  |
| **Static power (both comparators + logic)**         |     `PSTAT`     |         —         |   45   |        90        | `µW` |
| **Output logic high / low**                         | `VOH` / `VOL` | `VDD-0.1` / `0` |   —   | `VDD` / `0.1` |  `V`  |
| **Output rise / fall time ($10\%$--$90\%$)**    |  `tR` / `tF`  |         —         |   2.0   |        4.0        |  `ns`  |
| **Output load**                                     |      `CL`      |         —         |   —   |        TBD        |  `pF`  |
| **Active area (both comparators + AND gate)**       |     `AREA`     |         —         |   TBD   |        —        | `mm²` |

---

## 6. Architecture Notes

> *Placeholder: Architecture captures will be added here.*

* **Single Comparator Topology:** Each comparator channel will consist of a front-end operational transconductance amplifier (`OTA`) coupled with an internal decision circuit, followed by a second gain stage and an output inverter buffer (`INV`) to generate a clean rail-to-rail digital logic level.
* **Window Detection Logic:** Two matched instances of this multi-stage comparator architecture (one evaluating `VIN` against `VL`, and one against `VH`) will be combined through a custom $3.3\,\text{V}$ CMOS `AND` gate to produce the final window flag `OUT`.
* **Device Implementation:** All analog and digital subcircuits will be implemented using `Sky130A` 5V thick-oxide devices (`sky130_fd_pr__nfet_g5v0d10v5` and `sky130_fd_pr__pfet_g5v0d10v5`, $L_{\min} = 0.5\,\mu\text{m}$) to ensure reliable $3.3\,\text{V}$ operation.
* **External References & Layout Matching:** `VL` and `VH` will serve as external reference pins (no on-chip bandgap or resistor ladder will be included; reference generation is left to the system integrator). Both comparator instances will share a matched analog subcircuit layout using a **common-centroid configuration** to minimize input-referred offset and layout mismatch.
* **Provenance & Modularity:** Ported and scaled from our validated $1.2\,\text{V}$ Chipalooza 2 design (`sg13cmos5l_Wind_Comp`), incorporating modular provisions in the decision stage to tune hysteresis if additional noise immunity is required.

---

## 7. Circuit Schematics (Xschem)

> *Placeholder: Xschem schematic captures will be added here upon completion of circuit entry.*

### Top-Level Window Comparator Schematic

<!-- Uncomment the line below once the image is exported to doc/wind_comp_3v3_sch.png -->

<!-- ![Top-Level Schematic](doc/wind_comp_3v3_sch.png) -->

### Single Comparator Core (`OTA + Decision + 2nd Stage + INV`)

<!-- Uncomment the line below once the image is exported to doc/comparator_core_sch.png -->

<!-- ![Comparator Core Schematic](doc/comparator_core_sch.png) -->

---

## 8. Block & Slot Layout (Magic / KLayout)

> *Placeholder: Physical layout views will be added here upon completion of Magic / KLayout mask design and DRC/LVS sign-off.*

### Macro Block Layout

<!-- Uncomment the line below once the image is exported to doc/wind_comp_3v3_layout.png -->

<!-- ![Macro Layout](doc/wind_comp_3v3_layout.png) -->

### Chipalooza Slot Integration Layout

<!-- Uncomment the line below once the image is exported to doc/slot_layout.png -->

<!-- ![Slot Layout](doc/slot_layout.png) -->

---

## 9. Verification & Test Plan

The upcoming testbench suite will cover the following verifications using **ngspice** and **Xschem**:

* **DC Characterization:** Threshold/offset sweeps across process corners (`SS`, `FF`, `SF`, `FS`, `TT`), temperature range ($-40^\circ\text{C}$ to $125^\circ\text{C}$), and supply margins ($3.0\,\text{V}$ to $3.6\,\text{V}$), alongside Monte Carlo mismatch simulations ($200$--$500$ runs).
* **AC / Transient Characterization:** Overall pre-buffer DC gain (`AVDC`), CMRR, PSRR, propagation delays (`tPLH`/`tPHL`), rise/fall transition times ($10\%$--$90\%$), and hysteresis sweeps.
* **Power Characterization:** Quiescent static power dissipation across corners and dynamic switching energy per output transition.
* **Physical Verification:** DRC clean via **Magic** and **KLayout**, LVS clean via **Netgen** against SkyWater `Sky130A` 5V thick-oxide rules, followed by post-layout PEX simulation sign-off.

---

## 10. Repository Structure

```text
├── xschem/         # Manual schematic capture files and testbenches (to be populated)
├── sim/            # ngspice simulation scripts and raw output data
├── mag/            # Magic VLSI layout files
├── gds/            # Exported GDSII layout files
├── netlist/        # Extracted SPICE netlists for LVS and PEX
├── doc/            # Schematics, layout previews, proposal files, and datasheet
└── README.md       # Project documentation
```
