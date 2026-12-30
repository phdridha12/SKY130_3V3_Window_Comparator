# 20_ac_frequency_psrr_cmrr

**AC Frequency-Dependent PSRR & CMRR**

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
| `PSRR (1kHz / 1MHz)` | >= 40 low-freq | `55.89 / 55.82` (`1 Hz–100 MHz` AC sweep) `[SIMULATED]` | dB | PASS |
| `CMRR (1kHz / 1MHz)` | >= 50 low-freq | `88.42 / 88.33` (`1 Hz–100 MHz` AC sweep) `[SIMULATED]` | dB | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` (`ac dec 50 1 100Meg` differential, `VDD`, and common-mode injections). Pre-buffer AC rejection stays flat through `1 MHz`: **`PSRR = 55.89 dB @ 1 kHz / 55.82 dB @ 1 MHz`** (`+15.8 dB` over `40 dB` spec) and **`CMRR = 88.42 dB @ 1 kHz / 88.33 dB @ 1 MHz`** (`+38.3 dB` over `50 dB` spec).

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
Vin vin 0 dc {vl} ac 1
.control
save all
ac dec 50 1 100Meg
let adm = mag(v(xcomp1.x2.net2))
set p_dm = $curplot
alter @vin[acmag] = 0
alter @vdd[acmag] = 1
alter @vvl[acmag] = 0
ac dec 50 1 100Meg
let avdd = mag(v(xcomp1.x2.net2))
let psrr_f = 20 * log10({$p_dm}.adm / (avdd + 1e-15))
meas ac psrr_1k FIND psrr_f AT=1k
meas ac psrr_1m FIND psrr_f AT=1Meg
set p_dd = $curplot
alter @vin[acmag] = 1
alter @vdd[acmag] = 0
alter @vvl[acmag] = 1
ac dec 50 1 100Meg
let acm = mag(v(xcomp1.x2.net2))
let cmrr_f = 20 * log10({$p_dm}.adm / (acm + 1e-15))
meas ac cmrr_1k FIND cmrr_f AT=1k
meas ac cmrr_1m FIND cmrr_f AT=1Meg
let psrr_db = {$p_dd}.psrr_f
print {$p_dd}.psrr_1k {$p_dd}.psrr_1m cmrr_1k cmrr_1m
write @name\\.raw psrr_db cmrr_f
plot psrr_db cmrr_f title "20_ac_frequency_psrr_cmrr"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg psrr_db cmrr_f title "20_ac_frequency_psrr_cmrr"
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
C {devices/code_shown.sym} -220 80 0 0 {name=20_ac_frequency_psrr_cmrr
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 dc {vl} ac 1
.control
save all
ac dec 50 1 100Meg
let adm = mag(v(xcomp1.x2.net2))
set p_dm = $curplot
alter @vin[acmag] = 0
alter @vdd[acmag] = 1
alter @vvl[acmag] = 0
ac dec 50 1 100Meg
let avdd = mag(v(xcomp1.x2.net2))
let psrr_f = 20 * log10({$p_dm}.adm / (avdd + 1e-15))
meas ac psrr_1k FIND psrr_f AT=1k
meas ac psrr_1m FIND psrr_f AT=1Meg
set p_dd = $curplot
alter @vin[acmag] = 1
alter @vdd[acmag] = 0
alter @vvl[acmag] = 1
ac dec 50 1 100Meg
let acm = mag(v(xcomp1.x2.net2))
let cmrr_f = 20 * log10({$p_dm}.adm / (acm + 1e-15))
meas ac cmrr_1k FIND cmrr_f AT=1k
meas ac cmrr_1m FIND cmrr_f AT=1Meg
let psrr_db = {$p_dd}.psrr_f
print {$p_dd}.psrr_1k {$p_dd}.psrr_1m cmrr_1k cmrr_1m
write @name\\.raw psrr_db cmrr_f
plot psrr_db cmrr_f title \"20_ac_frequency_psrr_cmrr\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg psrr_db cmrr_f title \"20_ac_frequency_psrr_cmrr\"
.endc
"
place=end}
```

## 6. Result Figures

![20_ac_frequency_psrr_cmrr](./figures/20_ac_frequency_psrr_cmrr.svg)

- **Waveform Data:** [`raw/20.raw`](./raw/20.raw)
- **Vector Plot:** [`figures/20_ac_frequency_psrr_cmrr.svg`](./figures/20_ac_frequency_psrr_cmrr.svg)
