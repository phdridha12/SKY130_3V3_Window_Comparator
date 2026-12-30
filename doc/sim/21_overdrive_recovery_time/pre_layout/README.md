# 21_overdrive_recovery_time

**Overdrive Recovery Time**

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
| `trec_l` | Comparable to tPD (<= 50) | `38.60` (`0 V → 1.01 V`, `+10 mV` overdrive) `[SIMULATED]` | ns | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`pulse(0 1.01 500n 100p 100p 2u 4u)`, `tran 500p 2u`). Recovering from deep `0 V` rail saturation to `+10 mV` past `VL = 1.00 V` takes **`38.60 ns`**, well within the `≤ 50 ns` specification.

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
Vin vin 0 pulse(0 1.01 500n 100p 100p 2u 4u)
.control
save all
tran 500p 2u
meas tran trec_l TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
print trec_l
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title "21_overdrive_recovery_time"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title "21_overdrive_recovery_time"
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
C {devices/code_shown.sym} -220 80 0 0 {name=21_overdrive_recovery_time
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 pulse(0 1.01 500n 100p 100p 2u 4u)
.control
save all
tran 500p 2u
meas tran trec_l TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
print trec_l
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title \"21_overdrive_recovery_time\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title \"21_overdrive_recovery_time\"
.endc
"
place=end}
```

## 6. Result Figures

![21_overdrive_recovery_time](./figures/21_overdrive_recovery_time.svg)

- **Waveform Data:** [`raw/21.raw`](./raw/21.raw)
- **Vector Plot:** [`figures/21_overdrive_recovery_time.svg`](./figures/21_overdrive_recovery_time.svg)
