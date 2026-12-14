# Design Block Hierarchy — WINDCOMP_3v3 (SkyWater sky130A)

- **PDK:** SkyWater `sky130A` (130 nm CMOS, 5V thick-oxide devices: `sky130_fd_pr__nfet_g5v0d10v5`, `sky130_fd_pr__pfet_g5v0d10v5`)
- **Supply Voltage:** `VDD = 3.3 V` nominal (`3.0 V` to `3.6 V`)
- **Status:** `[PLANNED — MANUAL SCHEMATIC CAPTURE PENDING]`
- **Target Schematic Directory:** `schematic/xschem/` (to be populated manually in Xschem)

## Planned Top-Level & Sub-Blocks

| Block Name | Role | Planned Pins | Planned Child Instances / Devices | Target Path | Status |
| :--- | :---: | :--- | :--- | :--- | :---: |
| `wind_comp_3v3` | TOP | `vdd, vss, vin, vl, vh, en, vout` *(optional `ibias`)* | `xcomp_l:comparator_3v3`, `xcomp_h:comparator_3v3`, `xand:and2_3v3` | `schematic/xschem/wind_comp/wind_comp_3v3.sch` | `PENDING` |
| `comparator_3v3` | SUB | `vdd, vss, vinp, vinn, en, ibias, vout` | Front-end thick-oxide OTA + `decision_circuit_3v3` + `final_stage_ota_3v3` + `inv_3v3` | `schematic/xschem/comparator/comparator_3v3.sch` | `PENDING` |
| `decision_circuit_3v3` | SUB | `vdd, vss, vota, vota_n, vout` | Cross-coupled / diode-connected `sky130_fd_pr__pfet_g5v0d10v5` & `nfet_g5v0d10v5` (modular hysteresis option) | `schematic/xschem/decision_circuit/decision_circuit_3v3.sch` | `PENDING` |
| `final_stage_ota_3v3` | SUB | `vdd, vss, vop, vom, en, vout` | Differential-to-single-ended 3.3V thick-oxide gain stage + output buffer | `schematic/xschem/final_stage_ota/final_stage_ota_3v3.sch` | `PENDING` |
| `and2_3v3` | SUB | `vdd, vss, a, b, y` | Custom 3.3V thick-oxide CMOS NAND2 + INV combiner | `schematic/xschem/wind_comp/` | `PENDING` |
| `inv_3v3` | SUB | `vdd, vss, a, y` | Custom 3.3V thick-oxide CMOS output driver / inverter | `schematic/xschem/wind_comp/` | `PENDING` |
| `sky130_fd_pr__nfet_g5v0d10v5` | PRIM | `d, g, s, b` | SkyWater 5V thick-oxide NMOS ($L_{\min} = 0.5\,\mu\text{m}$) | `$PDK_ROOT/sky130A/libs.tech/xschem/` | PDK |
| `sky130_fd_pr__pfet_g5v0d10v5` | PRIM | `d, g, s, b` | SkyWater 5V thick-oxide PMOS ($L_{\min} = 0.5\,\mu\text{m}$) | `$PDK_ROOT/sky130A/libs.tech/xschem/` | PDK |

> **Note:** Update this hierarchy table with the exact detected `.sch`/`.sym` filenames, pin lists, and instance names once manual schematic capture in `schematic/xschem/` is complete.
