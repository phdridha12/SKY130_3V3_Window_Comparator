# Design Block Hierarchy — `WINDCOMP_3v3` (SkyWater `sky130A`)

- **PDK:** SkyWater `sky130A` (130 nm CMOS, 5 V thick-oxide `g5v0d10v5` + `sky130_fd_sc_hvl` 5 V standard cells)
- **Supply Voltage:** `VDD = 3.3 V` nominal (`3.0 V` to `3.6 V`) · Nominal Test Window `VL = 1.00 V / VH = 1.40 V` (`1.2 V` POR/BOD)
- **Pre-Layout Schematic Status:** **Captured & Verified (`26 / 26` Pre-Layout Suites PASS — 45/45 PVT, 1,000-run MC & 900-run PVT×MC; Suite `14` reserved for Post-Layout PEX)**
- **Schematic Directory:** [`../../schematic/xschem/`](../../schematic/xschem/)

## Block Hierarchy Tree

```text
wind_comp (TOP)
├── x1: comparator (Upper threshold: V+ = vh, V- = vin)
│   ├── M1–M10: Thick-oxide diff pair, PMOS mirror, bias mirror & power-down switches
│   ├── x1, x2: decision_circuit (Mirrored regenerative half-cells: M1–M3)
│   ├── x4: final_stage_ota (7-FET NMOS-input / PMOS-load 5T OTA + power-down clamps)
│   ├── x3: sky130_fd_sc_hvl__inv_1 (Enable inverter -> en_n)
│   └── x5: sky130_fd_sc_hvl__buf_1 (Rail-to-rail 3.3 V output buffer)
├── x2: comparator (Lower threshold: V+ = vin, V- = vl)
│   └── (identical sub-hierarchy)
└── x3: sky130_fd_sc_hvl__and2_1 (Window AND combiner -> vout)
```

## Implemented Top-Level, Sub-Blocks & Testbenches

| Block Name | Role | Pins | Child Instances / Devices | Path | Status |
| :--- | :-: | :--- | :--- | :--- | :-: |
| `wind_comp` | **TOP** | `vdd, vss, vin, vl, vh, en, ibias, vout` | `x1, x2: comparator`, `x3: sky130_fd_sc_hvl__and2_1` | `schematic/xschem/wind_comp/wind_comp.sch` | **VERIFIED (Pre)** |
| `comparator` | **SUB** | `vdd, vss, en, v+, v-, ibias, vout` | `M1–M10` (`g5v0d10v5`), `x1, x2: decision_circuit`, `x4: final_stage_ota`, `x3: inv_1`, `x5: buf_1` | `schematic/xschem/comparator/comparator.sch` | **VERIFIED (Pre)** |
| `decision_circuit` | **SUB** | `vdd, vss, vota, vota_n, vout` | `M1` (`pfet_g5v0d10v5`), `M2, M3` (`nfet_g5v0d10v5`, sub-unity ratio for zero random hysteresis) | `schematic/xschem/decision_circuit/decision_circuit.sch` | **VERIFIED (Pre)** |
| `final_stage_ota` | **SUB** | `vdd, vss, ibias, vop, vom, en, en_n, vout` | `M1, M3, M9` (`pfet_g5v0d10v5`), `M2, M4, M5, M8` (`nfet_g5v0d10v5`, NMOS-input 5T OTA) | `schematic/xschem/final_stage_ota/final_stage_ota.sch` | **VERIFIED (Pre)** |
| `wind_comp_tb` | **TB** | Top-level stimulus & 27 selectable suites | `xcomp1: wind_comp` (auto-routes to `testbenches/xschem/pre_layout/`) | `schematic/xschem/wind_comp/wind_comp_tb.sch` | **ACTIVE** |
| `wind_comp_pex_tb` | **TB** | Top-level PEX stimulus & 27 selectable suites | Extracted `pex/wind_comp_pex.spice` (auto-routes to `testbenches/xschem/post_layout/`) | `schematic/xschem/wind_comp/wind_comp_pex_tb.sch` | **STAGED** |
| `sky130_fd_sc_hvl__*` | **STD** | `A, (B), VGND, VNB, VPB, VPWR, X/Y` | SkyWater 5 V HVL digital standard cells (`and2_1`, `buf_1`, `inv_1`) | `$PDK_ROOT/$PDK/libs.ref/sky130_fd_sc_hvl/` | PDK |
| `sky130_fd_pr__*fet_g5v0d10v5` | **PRIM** | `d, g, s, b` | SkyWater 5 V thick-oxide NMOS & PMOS (`L_min = 0.50 µm`) | `$PDK_ROOT/$PDK/libs.tech/combined/continuous/` | PDK |
