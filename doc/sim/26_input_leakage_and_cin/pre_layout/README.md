# 26_input_leakage_and_cin

**Input Leakage Current & Input Capacitance (Cin)**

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
| `ileak` | Sub-nA leakage (<= 1 nA) | `0.00` (`< 1 fA` thick-oxide gate leakage) `[SIMULATED]` | pA | PASS |
| `cin_1meg` | Report Cin @ 1 MHz | `61.60` (`<= 100 fF` spec across both comparator inputs) `[SIMULATED]` | fF | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`op` + `ac dec 20 1k 10Meg` at `Vin = 1.20 V`). Thick-oxide `g5v0d10v5` input gates exhibit **`0.00 pA`** DC leakage (`≪ 1 nA`) and total input capacitance **`61.60 fF`** at `1 MHz` (`≤ 100 fF` spec across both parallel comparator input gates).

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
Vin vin 0 dc {vcm} ac 1
.control
save all
op
let ileak = abs(i(Vin))
set p_op = $curplot
ac dec 20 1k 10Meg
let cin = -imag(i(Vin)) / (2 * pi * frequency)
meas ac cin_1meg FIND cin AT=1Meg
print {$p_op}.ileak cin_1meg
write @name\\.raw cin
plot cin title "26_input_leakage_and_cin"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg cin title "26_input_leakage_and_cin"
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
C {devices/code_shown.sym} -220 80 0 0 {name=26_input_leakage_and_cin
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vcm} ac 1
.control
save all
op
let ileak = abs(i(Vin))
set p_op = $curplot
ac dec 20 1k 10Meg
let cin = -imag(i(Vin)) / (2 * pi * frequency)
meas ac cin_1meg FIND cin AT=1Meg
print {$p_op}.ileak cin_1meg
write @name\\.raw cin
plot cin title \"26_input_leakage_and_cin\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg cin title \"26_input_leakage_and_cin\"
.endc
"
place=end}
```

## 6. Result Figures

![26_input_leakage_and_cin](./figures/26_input_leakage_and_cin.svg)

- **Waveform Data:** [`raw/26.raw`](./raw/26.raw)
- **Vector Plot:** [`figures/26_input_leakage_and_cin.svg`](./figures/26_input_leakage_and_cin.svg)
