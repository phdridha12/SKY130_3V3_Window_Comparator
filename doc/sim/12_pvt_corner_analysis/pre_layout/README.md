# 12_pvt_corner_analysis

**PVT Corner Analysis (45 Corners: Process x VDD x Temp)**

| Field | Value |
| :--- | :--- |
| **Project** | `WINDCOMP_3v3_Verification_Suite` |
| **Target Block** | `wind_comp_3v3` (TOP) |
| **Verification Stage** | Pre-Layout Schematic (`wind_comp_3v3_tb`) |
| **Suite** | Proposal |
| **PDK Corner / Conditions** | `sky130A` · `tt, ss, ff, sf, fs (45 corners)` |
| **Hardcopy Target** | `../plots/@name\\.svg` |
| **Data Export** | `write` |
| **Overall Status** | `PASS` |

## 1. Measured Results Metrics

> **Verified Simulation Data (`[SIMULATED]`):** All 45 PVT corners were executed via `testbenches/ngspice_parallel_mc.py` (`ngspice-47`, `continuous/sky130.lib.spice`) and archived in `raw/` and `figures/`.

| Parameter | Target Spec | Measured Value | Unit | Status |
| :--- | :--- | :--- | :-: | :-: |
| `VTH_L / VTH_H` | 1.000 / 1.400 nominal | `0.99665–0.99985` / `1.40025–1.40315` (nom `0.99855 / 1.40145`) `[SIMULATED]` | V | PASS |
| `VOS (worst vos_l / vos_h)` | <= +-15 across 45 PVT | `-3.35 to -0.15` / `+0.25 to +3.15` (nom `-1.45 / +1.45`) `[SIMULATED]` | mV | PASS |
| `VOH / VOL` | VOH >= 2.90 / VOL <= 0.10 | `2.99997–3.59999` / `7.03 nV–371.9 nV` `[SIMULATED]` | V | PASS |
| `PSTAT` | <= 90 (Typ 45) | `62.06–82.93` (nom `72.79`, max `82.93 @ ff/125°C/3.6V`) `[SIMULATED]` | uW | PASS |
| `Overall Pass Rate` | 45 / 45 corners | `45 / 45` (`100.0%`, `0` failures) `[SIMULATED]` | % | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` across all **45 PVT corners** (`tt, ss, ff, sf, fs × −40, 27, 125 °C × 3.0, 3.3, 3.6 V`) using `testbenches/ngspice_parallel_mc.py` with `S15_FINAL2` low-VOS/sub-25 ns sizing (`comparator` `M1,M3 = 1.2/2.2 m=2`, `M2,M4 = 4.0/1.0 m=4`, `M5 = 0.42/1.5 m=8`; `decision_circuit` `M1 = 2.4/2.2 nf=2`, `M2 = 0.65/0.75 m=2`, `M3 = 0.58/0.75 m=2`; `final_stage_ota` NMOS-input 5T OTA with `M2,M4 = 0.75/0.5 m=2`, `M5 = 0.42/1.5 m=6`). **All 45 / 45 corners passed (100% yield, 0 failures)**: worst-case `PSTAT` is **`82.93 µW`** (`ff/125°C/3.6V`, `7.1 µW` below the `90 µW` ceiling), nominal `PSTAT` is `72.79 µW`, worst-case offset across all 45 corners is `|VOS| ≤ 3.35 mV` (`4.5×` below `±15 mV`), and `VOH/VOL` track the rails cleanly (`VOH ≥ VDD − 30 µV`, `VOL ≤ 372 nV`).

## 3. Principal Code (`principal.spice`)

```spice
* Shared Environment & Bias Parameters — WINDCOMP_3v3 (SkyWater sky130A, 3.3 V)
* Nominal 1.2 V POR / Brown-Out / Over-Voltage Window: VL = 1.00 V, VH = 1.40 V (vcm=1.20 V, vrise=0.20 V)
* Note: Pin/node names assume vdd, vss, vin, vl, vh, en, vout (and optional ibias).
.param vdd=3.3 vss=0 vcm=1.2 vrise=0.2
.param vh={vcm+vrise} vl={vcm-vrise}
.param ibias=2u en=3.3 cload=0.1p rload=1G
.param fin=10k vamp=1.65 tnom=27
.param ac_vdd=0 ac_vss=0
.temp {tnom}
.option method=gear
.option savecurrents
.option filetype=ascii
.option color0=white
.option color1=black
.option hcopydevtype=svg
Vdd vdd 0 dc {vdd} ac {ac_vdd}
Vvh vh 0 dc {vh}
Cload vout 0 {cload}
Rload vout vss {rload}
Vvl vl 0 dc {vl} ac 0
Ibias vdd ibias dc {ibias}
Vss vss 0 dc {vss} ac {ac_vss}
Ven en 0 dc {en}
```

## 4. Active Code (`active.spice`)

```spice
**nr_mc_sims=1
**nr_workers=6
**pvt_process = tt, ss, ff, sf, fs
**pvt_temp = -40, 27, 125
**pvt_vdd = 3.0, 3.3, 3.6
**results_plot_begin
**vth_l [V]
**vth_h [V]
**vos_l [V], <-15m, >15m
**vos_h [V], <-15m, >15m
**win_w [V]
**voh [V], <2.9
**vol [V], >0.1
**pstat [W], >90u
**results_plot_end
Vin vin 0 dc {vcm}
.control
save v(vin) v(vout) v(vdd) v(vl) v(vh) i(vdd)
op
let vdd_op = v(vdd)
let vmid_op = v(vdd) / 2
let vl_op = v(vl)
let vh_op = v(vh)
let vcm_op = v(vin)
let pstat_op = -i(vdd) * v(vdd)
set vdd_val = $&vdd_op
set vmid_val = $&vmid_op
set vl_val = $&vl_op
set vh_val = $&vh_op
set vcm_val = $&vcm_op
set pstat_val = $&pstat_op
dc Vin 0 $vdd_val 5m
meas dc vth_l WHEN v(vout)=$vmid_val RISE=1
meas dc vth_h WHEN v(vout)=$vmid_val FALL=1
meas dc voh MAX v(vout)
meas dc vol MIN v(vout)
set vth_l_val = $&vth_l
set vth_h_val = $&vth_h
set voh_val = $&voh
set vol_val = $&vol
let v_lo = $vth_l_val - 0.020
let v_hi = $vth_l_val + 0.020
set v_lo_val = $&v_lo
set v_hi_val = $&v_hi
dc Vin $v_lo_val $v_hi_val 100u
meas dc vth_l_fine WHEN v(vout)=$vmid_val RISE=1
set vth_l_val = $&vth_l_fine
let vh_lo = $vth_h_val - 0.020
let vh_hi = $vth_h_val + 0.020
set vh_lo_val = $&vh_lo
set vh_hi_val = $&vh_hi
dc Vin $vh_lo_val $vh_hi_val 100u
meas dc vth_h_fine WHEN v(vout)=$vmid_val FALL=1
set vth_h_val = $&vth_h_fine
let vos_l_f = $vth_l_val - $vl_val
let vos_h_f = $vth_h_val - $vh_val
let win_w_f = $vth_h_val - $vth_l_val
set vos_l_val = $&vos_l_f
set vos_h_val = $&vos_h_f
set win_w_val = $&win_w_f
let vth_l = $vth_l_val
let vth_h = $vth_h_val
let vos_l = $vos_l_val
let vos_h = $vos_h_val
let win_w = $win_w_val
let voh = $voh_val
let vol = $vol_val
let pstat = $pstat_val
echo results_save_begin
print vth_l
print vth_h
print vos_l
print vos_h
print win_w
print voh
print vol
print pstat
echo results_save_end
.endc
```

## 5. Xschem `code_shown.sym` Snippets (`xschem_code_shown.txt`)

```text
C {devices/code_shown.sym} -220 -160 0 0 {name=PRINCIPAL_BLOCK
only_toplevel=true
format="tcleval( @value )"
value="
* Shared Environment & Bias Parameters — WINDCOMP_3v3 (SkyWater sky130A, 3.3 V)
* Nominal 1.2 V POR / Brown-Out / Over-Voltage Window: VL = 1.00 V, VH = 1.40 V (vcm=1.20 V, vrise=0.20 V)
* Note: Pin/node names assume vdd, vss, vin, vl, vh, en, vout (and optional ibias).
.param vdd=3.3 vss=0 vcm=1.2 vrise=0.2
.param vh={vcm+vrise} vl={vcm-vrise}
.param ibias=2u en=3.3 cload=0.1p rload=1G
.param fin=10k vamp=1.65 tnom=27
.param ac_vdd=0 ac_vss=0
.temp {tnom}
.option method=gear
.option savecurrents
.option filetype=ascii
.option color0=white
.option color1=black
.option hcopydevtype=svg
Vdd vdd 0 dc {vdd} ac {ac_vdd}
Vvh vh 0 dc {vh}
Cload vout 0 {cload}
Rload vout vss {rload}
Vvl vl 0 dc {vl} ac 0
Ibias vdd ibias dc {ibias}
Vss vss 0 dc {vss} ac {ac_vss}
Ven en 0 dc {en}
"
place=header}
C {devices/code_shown.sym} -220 80 0 0 {name=12_pvt_corner_analysis
only_toplevel=true
format="tcleval( @value )"
value="
**nr_mc_sims=1
**nr_workers=6
**pvt_process = tt, ss, ff, sf, fs
**pvt_temp = -40, 27, 125
**pvt_vdd = 3.0, 3.3, 3.6
**results_plot_begin
**vth_l [V]
**vth_h [V]
**vos_l [V], <-15m, >15m
**vos_h [V], <-15m, >15m
**win_w [V]
**voh [V], <2.9
**vol [V], >0.1
**pstat [W], >90u
**results_plot_end
Vin vin 0 dc {vcm}
.control
save v(vin) v(vout) v(vdd) v(vl) v(vh) i(vdd)
op
let vdd_op = v(vdd)
let vmid_op = v(vdd) / 2
let vl_op = v(vl)
let vh_op = v(vh)
let vcm_op = v(vin)
let pstat_op = -i(vdd) * v(vdd)
set vdd_val = $&vdd_op
set vmid_val = $&vmid_op
set vl_val = $&vl_op
set vh_val = $&vh_op
set vcm_val = $&vcm_op
set pstat_val = $&pstat_op
dc Vin 0 $vdd_val 5m
meas dc vth_l WHEN v(vout)=$vmid_val RISE=1
meas dc vth_h WHEN v(vout)=$vmid_val FALL=1
meas dc voh MAX v(vout)
meas dc vol MIN v(vout)
set vth_l_val = $&vth_l
set vth_h_val = $&vth_h
set voh_val = $&voh
set vol_val = $&vol
let v_lo = $vth_l_val - 0.020
let v_hi = $vth_l_val + 0.020
set v_lo_val = $&v_lo
set v_hi_val = $&v_hi
dc Vin $v_lo_val $v_hi_val 100u
meas dc vth_l_fine WHEN v(vout)=$vmid_val RISE=1
set vth_l_val = $&vth_l_fine
let vh_lo = $vth_h_val - 0.020
let vh_hi = $vth_h_val + 0.020
set vh_lo_val = $&vh_lo
set vh_hi_val = $&vh_hi
dc Vin $vh_lo_val $vh_hi_val 100u
meas dc vth_h_fine WHEN v(vout)=$vmid_val FALL=1
set vth_h_val = $&vth_h_fine
let vos_l_f = $vth_l_val - $vl_val
let vos_h_f = $vth_h_val - $vh_val
let win_w_f = $vth_h_val - $vth_l_val
set vos_l_val = $&vos_l_f
set vos_h_val = $&vos_h_f
set win_w_val = $&win_w_f
let vth_l = $vth_l_val
let vth_h = $vth_h_val
let vos_l = $vos_l_val
let vos_h = $vos_h_val
let win_w = $win_w_val
let voh = $voh_val
let vol = $vol_val
let pstat = $pstat_val
echo results_save_begin
print vth_l
print vth_h
print vos_l
print vos_h
print win_w
print voh
print vol
print pstat
echo results_save_end
.endc
"
place=end}
```

## 6. Result Figures

![PVT Corner Comparison](./figures/wind_comp_tb_pvt_comparison.svg)

![PVT Distributions](./figures/wind_comp_tb_histograms.svg)

![PVT Pass/Fail Status](./figures/wind_comp_tb_status.svg)

- **Full Corner Data:** [`raw/wind_comp_tb_mc_results.csv`](./raw/wind_comp_tb_mc_results.csv) · [`raw/wind_comp_tb_pvt_summary.csv`](./raw/wind_comp_tb_pvt_summary.csv) · [`raw/wind_comp_tb_netlist_snapshot.spice`](./raw/wind_comp_tb_netlist_snapshot.spice)
- **Vector Plots:** [`wind_comp_tb_pvt_comparison.svg`](./figures/wind_comp_tb_pvt_comparison.svg) · [`wind_comp_tb_histograms.svg`](./figures/wind_comp_tb_histograms.svg) · [`wind_comp_tb_status.svg`](./figures/wind_comp_tb_status.svg)
