# 27_combined_pvt_mc_worst_case_yield

**Combined PVT + Monte Carlo Worst-Case Yield (450 Runs)**

| Field | Value |
| :--- | :--- |
| **Project** | `WINDCOMP_3v3_Verification_Suite` |
| **Target Block** | `wind_comp_3v3` (TOP) |
| **Verification Stage** | Post-Layout PEX (`wind_comp_3v3_pex_tb`) |
| **Suite** | General |
| **PDK Corner / Conditions** | `sky130A` · `tt_mm x 9 PVT x 50 MC (450 runs)` |
| **Hardcopy Target** | `../plots/@name\\.svg` |
| **Data Export** | `write` |
| **Overall Status** | `PENDING` |

## 1. Measured Results Metrics

> **Zero Fabrication Policy:** Measured values remain `TBD` until manual schematic capture / layout extraction is completed and executed in `ngspice`.

| Parameter | Target Spec | Measured Value | Unit | Status |
| :--- | :--- | :--- | :-: | :-: |
| `VOS (worst-case 3-sigma)` | <= +-25 across PVT x MC (untrimmed thick-oxide) | TBD | mV | PENDING |
| `VOH / VOL` | VOH >= 2.90 / VOL <= 0.10 | TBD | V | PENDING |
| `PSTAT` | <= 90 (Typ 45) | TBD | uW | PENDING |
| `Combined Yield` | >= 99.7% (3-sigma) | TBD | % | PENDING |

## 2. Engineering Notes

*Pending ngspice execution. Paste verified ngspice log summary and measurement outputs here once simulated.*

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
**nr_mc_sims=50
**nr_workers=8
**pvt_process = tt_mm
**pvt_temp = -40, 27, 125
**pvt_vdd = 3.0, 3.3, 3.6
**results_plot_begin
**vth_l [V]
**vth_h [V]
**vos_l [V], <-25m, >25m
**vos_h [V], <-25m, >25m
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
let v_sw_lo = $vl_val - 0.20
let v_sw_hi = $vh_val + 0.20
set v_sw_lo_val = $&v_sw_lo
set v_sw_hi_val = $&v_sw_hi
dc Vin $v_sw_lo_val $v_sw_hi_val 10m
meas dc vth_l WHEN v(vout)=$vmid_val RISE=1
meas dc vth_h WHEN v(vout)=$vmid_val FALL=LAST
meas dc voh MAX v(vout)
meas dc vol MIN v(vout)
set vth_l_val = $&vth_l
set vth_h_val = $&vth_h
set voh_val = $&voh
set vol_val = $&vol
let v_lo = $vth_l_val - 0.015
let v_hi = $vth_l_val + 0.015
set v_lo_val = $&v_lo
set v_hi_val = $&v_hi
dc Vin $v_lo_val $v_hi_val 200u
meas dc vth_l_fine WHEN v(vout)=$vmid_val RISE=1
set vth_l_val = $&vth_l_fine
let vh_lo = $vth_h_val - 0.015
let vh_hi = $vth_h_val + 0.015
set vh_lo_val = $&vh_lo
set vh_hi_val = $&vh_hi
dc Vin $vh_lo_val $vh_hi_val 200u
meas dc vth_h_fine WHEN v(vout)=$vmid_val FALL=LAST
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
C {devices/code_shown.sym} -220 80 0 0 {name=27_combined_pvt_mc_worst_case_yield
only_toplevel=true
format="tcleval( @value )"
value="
**nr_mc_sims=50
**nr_workers=8
**pvt_process = tt_mm
**pvt_temp = -40, 27, 125
**pvt_vdd = 3.0, 3.3, 3.6
**results_plot_begin
**vth_l [V]
**vth_h [V]
**vos_l [V], <-25m, >25m
**vos_h [V], <-25m, >25m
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
let v_sw_lo = $vl_val - 0.20
let v_sw_hi = $vh_val + 0.20
set v_sw_lo_val = $&v_sw_lo
set v_sw_hi_val = $&v_sw_hi
dc Vin $v_sw_lo_val $v_sw_hi_val 10m
meas dc vth_l WHEN v(vout)=$vmid_val RISE=1
meas dc vth_h WHEN v(vout)=$vmid_val FALL=LAST
meas dc voh MAX v(vout)
meas dc vol MIN v(vout)
set vth_l_val = $&vth_l
set vth_h_val = $&vth_h
set voh_val = $&voh
set vol_val = $&vol
let v_lo = $vth_l_val - 0.015
let v_hi = $vth_l_val + 0.015
set v_lo_val = $&v_lo
set v_hi_val = $&v_hi
dc Vin $v_lo_val $v_hi_val 200u
meas dc vth_l_fine WHEN v(vout)=$vmid_val RISE=1
set vth_l_val = $&vth_l_fine
let vh_lo = $vth_h_val - 0.015
let vh_hi = $vth_h_val + 0.015
set vh_lo_val = $&vh_lo
set vh_hi_val = $&vh_hi
dc Vin $vh_lo_val $vh_hi_val 200u
meas dc vth_h_fine WHEN v(vout)=$vmid_val FALL=LAST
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

*Pending simulation. Export SVG waveforms to `figures/27_combined_pvt_mc_worst_case_yield.svg` and raw outputs to `raw/`.*
