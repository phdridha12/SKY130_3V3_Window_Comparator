# 15_transistor_intrinsic_speed_ft_gmid

**Transistor Intrinsic Speed & Sizing (fT, gm/ID, Vdsat)**

| Field | Value |
| :--- | :--- |
| **Project** | `WINDCOMP_3v3_Verification_Suite` |
| **Target Block** | `wind_comp_3v3` (TOP) |
| **Verification Stage** | Pre-Layout Schematic (`wind_comp_3v3_tb`) |
| **Suite** | General |
| **PDK Corner / Conditions** | `sky130A` · `tt` |
| **Hardcopy Target** | `../plots/@name\\.svg` |
| **Data Export** | `write` |
| **Overall Status** | `PASS` |

## 1. Measured Results Metrics

> **Verified Simulation Data (`[SIMULATED]`):** All measured values below were extracted directly from real `ngspice-47` simulation outputs archived in `raw/` and `figures/`.

| Parameter | Target Spec | Measured Value | Unit | Status |
| :--- | :--- | :--- | :-: | :-: |
| `ft_m1` | Report transit freq | `169.73` (`L = 1.0 µm` low-VOS input pair) `[SIMULATED]` | MHz | PASS |
| `gmid_m1` | 10 - 20 (mod. inv.) | `18.78` (`gm = 31.95 µS`, `ID = 1.702 µA`) `[SIMULATED]` | S/A | PASS |
| `av0_m1 (gm/gds)` | Report intrinsic gain | `445.48` (`52.98 dB` single-FET gain) `[SIMULATED]` | V/V | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` on input pair device `xcomp1.x2.xm2` (`sky130_fd_pr__nfet_g5v0d10v5`, `W = 4.0 µm`, `L = 1.0 µm`, `m = 4`) at `Vin = VL = 1.00 V`. Operates solidly in moderate inversion (`gm/ID = 18.78 S/A` within the `10–20 S/A` target) with high intrinsic gain (`av0 = 445.5 V/V`, `53.0 dB`) and `fT = 169.73 MHz`.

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
Vin vin 0 dc {vl}
.control
save all @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gm] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[id] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[cgg] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[vds] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[vth] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gds]
op
let gm_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gm]
let id_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[id]
let cgg_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[cgg]
let gds_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gds]
let gmid_m1 = gm_m1 / id_m1
let ft_m1 = gm_m1 / (2 * pi * cgg_m1)
let av0_m1 = gm_m1 / gds_m1
set p_op = $curplot
dc Vin 0.75 2.80 20m
let gm_sw = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gm]
let id_sw = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[id]
let cgg_sw = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[cgg]
let gmid_sw = gm_sw / id_sw
let ft_sw = gm_sw / (2 * pi * cgg_sw)
print {$p_op}.gm_m1 {$p_op}.id_m1 {$p_op}.gmid_m1 {$p_op}.ft_m1 {$p_op}.av0_m1
write @name\\.raw v(vin) ft_sw gmid_sw
plot ft_sw title "15_transistor_intrinsic_speed_ft_gmid"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg ft_sw title "15_transistor_intrinsic_speed_ft_gmid"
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
C {devices/code_shown.sym} -220 80 0 0 {name=15_transistor_intrinsic_speed_ft_gmid
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vl}
.control
save all @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gm] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[id] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[cgg] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[vds] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[vth] @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gds]
op
let gm_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gm]
let id_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[id]
let cgg_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[cgg]
let gds_m1 = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gds]
let gmid_m1 = gm_m1 / id_m1
let ft_m1 = gm_m1 / (2 * pi * cgg_m1)
let av0_m1 = gm_m1 / gds_m1
set p_op = $curplot
dc Vin 0.75 2.80 20m
let gm_sw = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[gm]
let id_sw = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[id]
let cgg_sw = @m.xcomp1.x2.xm2.msky130_fd_pr__nfet_g5v0d10v5[cgg]
let gmid_sw = gm_sw / id_sw
let ft_sw = gm_sw / (2 * pi * cgg_sw)
print {$p_op}.gm_m1 {$p_op}.id_m1 {$p_op}.gmid_m1 {$p_op}.ft_m1 {$p_op}.av0_m1
write @name\\.raw v(vin) ft_sw gmid_sw
plot ft_sw title \"15_transistor_intrinsic_speed_ft_gmid\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg ft_sw title \"15_transistor_intrinsic_speed_ft_gmid\"
.endc
"
place=end}
```

## 6. Result Figures

![15_transistor_intrinsic_speed_ft_gmid](./figures/15_transistor_intrinsic_speed_ft_gmid.svg)

- **Waveform Data:** [`raw/15.raw`](./raw/15.raw)
- **Vector Plot:** [`figures/15_transistor_intrinsic_speed_ft_gmid.svg`](./figures/15_transistor_intrinsic_speed_ft_gmid.svg)
