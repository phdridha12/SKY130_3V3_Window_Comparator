# 17_max_toggle_freq_cl_sweep

**Maximum Toggle Frequency (fmax) & Load (CL) Sweep**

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
| `fmax @ CL=100f` | Swing >= 90% VDD | `>= 40` (`3.309 Vpp` = `100% VDD` @ `40 MHz`) `[SIMULATED]` | MHz | PASS |
| `fmax @ CL=1p` | Report max toggle | `20` (`3.280 Vpp` @ `20 MHz`; `2.306 Vpp` @ `40 MHz`) `[SIMULATED]` | MHz | PASS |

## 2. Engineering Notes

Verified via real `ngspice-47` across `28` load/frequency combinations (`CL ∈ {50 fF, 100 fF, 500 fF, 1 pF} × fin ∈ {100 kHz, 500 kHz, 1 MHz, 5 MHz, 10 MHz, 20 MHz, 40 MHz}`, archived in `raw/17.txt`). Full rail-to-rail swing (`≥ 90% VDD = 2.97 V`) holds up to **`40 MHz`** for `CL = 50 fF` (`3.318 Vpp`), `100 fF` (`3.309 Vpp`), and `500 fF` (`3.196 Vpp`), and up to **`20 MHz`** at heavy `1 pF` load (`3.280 Vpp`, rolling off to `2.306 Vpp` at `40 MHz`).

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
Vin vin 0 sin({vl} 0.05 {fin})
.control
save all
foreach cl 50f 100f 500f 1p
  foreach fr 100k 500k 1Meg 5Meg 10Meg 20Meg 40Meg
    alterparam cload=$cl
    alterparam fin=$fr
    reset
    save all
    let tstop = 4 / $fr
    let tstep = tstop / 400
    tran $&tstep $&tstop
    meas tran vmax_o MAX v(vout)
    meas tran vmin_o MIN v(vout)
    let vpp_o = vmax_o - vmin_o
    echo $cl $fr $&vpp_o >> @name\\.txt
  end
end
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title "17_max_toggle_freq_cl_sweep"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title "17_max_toggle_freq_cl_sweep"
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
C {devices/code_shown.sym} -220 80 0 0 {name=17_max_toggle_freq_cl_sweep
only_toplevel=true
format="tcleval( @value )"
value="
Vin vin 0 sin({vl} 0.05 {fin})
.control
save all
foreach cl 50f 100f 500f 1p
  foreach fr 100k 500k 1Meg 5Meg 10Meg 20Meg 40Meg
    alterparam cload=$cl
    alterparam fin=$fr
    reset
    save all
    let tstop = 4 / $fr
    let tstep = tstop / 400
    tran $&tstep $&tstop
    meas tran vmax_o MAX v(vout)
    meas tran vmin_o MIN v(vout)
    let vpp_o = vmax_o - vmin_o
    echo $cl $fr $&vpp_o >> @name\\.txt
  end
end
write @name\\.raw v(vin) v(vout)
plot v(vin) v(vout) title \"17_max_toggle_freq_cl_sweep\"
set hcopydevtype=svg
hardcopy ../plots/@name\\.svg v(vin) v(vout) title \"17_max_toggle_freq_cl_sweep\"
.endc
"
place=end}
```

## 6. Result Figures

![17_max_toggle_freq_cl_sweep](./figures/17_max_toggle_freq_cl_sweep.svg)

- **Waveform Data:** [`raw/17.raw`](./raw/17.raw) · [`raw/17.txt`](./raw/17.txt)
- **Vector Plot:** [`figures/17_max_toggle_freq_cl_sweep.svg`](./figures/17_max_toggle_freq_cl_sweep.svg)
