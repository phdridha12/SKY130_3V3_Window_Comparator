# 25_bias_current_sensitivity_sweep

**Bias Current Sensitivity Sweep (ibias)**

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
| `tplh / tphl @ 1u` | Report worst delay | `32.35 / 41.19` (`19.53 / 24.18 @ 2 µA`; `8.55 / 10.01 @ 10 µA`) `[SIMULATED]` | ns | PASS |
| `pstat @ 10u` | Report max power | `256.47` (`32.69 µW @ 1 µA`; `63.04 µW @ 2 µA`; `143.28 µW @ 5 µA`) `[SIMULATED]` | uW | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` across `ibias ∈ {1, 2, 5, 10} µA` (`±10 mV` overdrive, `tran 500p 5u`, archived in `raw/25.txt`). Clean monotonic speed-power trade-off: `1 µA → 32.69 µW / 32.4–41.2 ns`, `2 µA → 63.04 µW (OP @ 0.99 V; 72.79 µW @ 1.20 V) / 19.5–24.2 ns`, `5 µA → 143.28 µW / 11.4–13.8 ns`, `10 µA → 256.47 µW / 8.6–10.0 ns`.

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
Vin vin 0 pulse(0.99 1.01 500n 100p 100p 2u 4u)
.control
save all
foreach ib 1u 2u 5u 10u
  alterparam ibias=$ib
  reset
  save all
  op
  let pstat = -i(Vdd) * v(vdd)
  set pstat_val = $&pstat
  tran 500p 5u
  meas tran tplh TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
  meas tran tphl TRIG v(vin) VAL=1.00 FALL=1 TARG v(vout) VAL=1.65 FALL=1
  echo $ib $pstat_val $&tplh $&tphl >> @name\\.txt
end
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title "25_bias_current_sensitivity_sweep"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title "25_bias_current_sensitivity_sweep"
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
C {devices/code_shown.sym} -220 80 0 0 {name=25_bias_current_sensitivity_sweep
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 pulse(0.99 1.01 500n 100p 100p 2u 4u)
.control
save all
foreach ib 1u 2u 5u 10u
  alterparam ibias=$ib
  reset
  save all
  op
  let pstat = -i(Vdd) * v(vdd)
  set pstat_val = $&pstat
  tran 500p 5u
  meas tran tplh TRIG v(vin) VAL=1.00 RISE=1 TARG v(vout) VAL=1.65 RISE=1
  meas tran tphl TRIG v(vin) VAL=1.00 FALL=1 TARG v(vout) VAL=1.65 FALL=1
  echo $ib $pstat_val $&tplh $&tphl >> @name\\.txt
end
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title \"25_bias_current_sensitivity_sweep\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title \"25_bias_current_sensitivity_sweep\"
.endc
"
place=end}
```

## 6. Result Figures

![25_bias_current_sensitivity_sweep](./figures/25_bias_current_sensitivity_sweep.svg)

- **Waveform Data:** [`raw/25.raw`](./raw/25.raw) · [`raw/25.txt`](./raw/25.txt)
- **Vector Plot:** [`figures/25_bias_current_sensitivity_sweep.svg`](./figures/25_bias_current_sensitivity_sweep.svg)
