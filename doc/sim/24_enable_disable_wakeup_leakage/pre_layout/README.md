# 24_enable_disable_wakeup_leakage

**Enable / Disable Wake-Up & Standby Leakage (en)**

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
| `istby` | Sub-uA standby (<= 10 nA) | `0.174` (`174.0 pA` @ `EN = 0 V`, gated `Ibias`) `[SIMULATED]` | nA | PASS |
| `twake / tdis` | Report wake/dis (<= 50) | `44.10 / 1.13` (`EN` `0 ↔ 3.3 V`, `tran 500p`) `[SIMULATED]` | ns | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`EN` and `Ibias` pulsed `0 ↔ nominal` at `500 ns`, `tran 500p 4u`). Power-down standby leakage is only **`174.0 pA` (`0.174 nA`)** (`57×` below the `10 nA` spec), wake-up latency is **`44.10 ns`** (`≤ 50 ns`), and disable shutoff takes **`1.13 ns`**.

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
Vin vin 0 dc {vcm}
.control
save all
alter @ven[pulse] = [ 0 3.3 500n 1n 1n 2u 4u ]
alter @ibias[pulse] = [ 0 2u 500n 1n 1n 2u 4u ]
tran 500p 4u
let idd = -i(Vdd)
meas tran istby FIND idd AT=400n
meas tran twake TRIG v(en) VAL=1.65 RISE=1 TARG v(vout) VAL=1.65 RISE=1
meas tran tdis TRIG v(en) VAL=1.65 FALL=1 TARG v(vout) VAL=1.65 FALL=1
print istby twake tdis
write @name\\.raw v(en) v(vout)
plot v(en) v(vout) title "24_enable_disable_wakeup_leakage"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(en) v(vout) title "24_enable_disable_wakeup_leakage"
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
C {devices/code_shown.sym} -220 80 0 0 {name=24_enable_disable_wakeup_leakage
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm}
.control
save all
alter @ven[pulse] = [ 0 3.3 500n 1n 1n 2u 4u ]
alter @ibias[pulse] = [ 0 2u 500n 1n 1n 2u 4u ]
tran 500p 4u
let idd = -i(Vdd)
meas tran istby FIND idd AT=400n
meas tran twake TRIG v(en) VAL=1.65 RISE=1 TARG v(vout) VAL=1.65 RISE=1
meas tran tdis TRIG v(en) VAL=1.65 FALL=1 TARG v(vout) VAL=1.65 FALL=1
print istby twake tdis
write @name\\.raw v(en) v(vout)
plot v(en) v(vout) title \"24_enable_disable_wakeup_leakage\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(en) v(vout) title \"24_enable_disable_wakeup_leakage\"
.endc
"
place=end}
```

## 6. Result Figures

![24_enable_disable_wakeup_leakage](./figures/24_enable_disable_wakeup_leakage.svg)

- **Waveform Data:** [`raw/24.raw`](./raw/24.raw)
- **Vector Plot:** [`figures/24_enable_disable_wakeup_leakage.svg`](./figures/24_enable_disable_wakeup_leakage.svg)
