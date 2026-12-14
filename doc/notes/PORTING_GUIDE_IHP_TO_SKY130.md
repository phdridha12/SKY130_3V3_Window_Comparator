# Engineering Porting Guide: Migrating from 1.2V IHP SG13G2 to 3.3V SkyWater SKY130

**Author**: Ridha FARAH (Lead IC Designer)  
**Source Design**: [sg13cmos5l_Wind_Comp (1.2V IHP SG13G2)](https://github.com/phdridha12/sg13cmos5l_Wind_Comp)  
**Target Design**: `wind_comp_3v3` (3.3V SkyWater SKY130A Open PDK)  
**Context**: Chipalooza 4 Competition Submission  

---

## 1. Architectural & Technology Comparison

The table below contrasts the fundamental semiconductor and device physics differences between the original 1.2V IHP implementation and the new 3.3V SkyWater SKY130 entry:

| Technology Parameter | IHP SG13G2 (Previous Baseline) | SkyWater SKY130A (Chipalooza 4 Entry) | Engineering Impact & Design Trade-off |
| :--- | :---: | :---: | :--- |
| **Technology Node** | 130 nm CMOS / BiCMOS | 130 nm CMOS | Same photolithography node; different foundry oxide rules |
| **Nominal Supply ($V_{DD}$)** | **$1.20\,\text{V}$** | **$3.30\,\text{V}$** | Headroom expands by $+2.1\,\text{V}$ ($+175\%$), allowing wide-swing analog signals |
| **Device Model Family** | `sg13_lv_nmos` / `sg13_lv_pmos` | `sky130_fd_pr__nfet_g5v0d10v5` / `pfet_g5v0d10v5` | Thick-oxide devices rated for 5.0V/3.3V safe continuous operation |
| **Physical Gate Oxide ($t_{ox}$)** | $\approx 2.4\,\text{nm}$ | $\approx 12.5\,\text{nm}$ | Oxide capacitance $C_{ox}$ drops from $14.4\,\text{fF}/\mu\text{m}^2$ to $2.76\,\text{fF}/\mu\text{m}^2$ |
| **Minimum Channel Length ($L_{min}$)**| $0.13\,\mu\text{m}$ | $0.50\,\mu\text{m}$ | Channel length scaled up to $0.8\,\mu\text{m} - 1.0\,\mu\text{m}$ for high intrinsic gain $g_m r_o$ |
| **Threshold Voltages ($V_{TH0}$)** | $V_{tn} \approx 0.42\,\text{V}$, $V_{tp} \approx -0.45\,\text{V}$ | $V_{tn} \approx 0.78\,\text{V}$, $V_{tp} \approx -0.88\,\text{V}$ | Higher $V_{th}$ requires higher gate drive, easily supported by 3.3V supply |
| **Pelgrom Matching Factor ($A_{Vth}$)**| $\approx 4.2\,\text{mV}\cdot\mu\text{m}$ | $\approx 6.0\,\text{mV}\cdot\mu\text{m}$ | Larger gate area ($W \times L = 10\,\mu\text{m}^2$) selected to ensure $\sigma(V_{OS}) \le 3.12\,\text{mV}$ |
| **Built-in Hysteresis** | None ($0\,\text{mV}$) | Designed $15.2\,\text{mV}$ | Eliminates noise chatter when monitoring noisy sensor baselines |
| **Input Common-Mode Range** | $0.30\,\text{V}$ to $0.90\,\text{V}$ | $0.75\,\text{V}$ to $2.80\,\text{V}$ | Usable dynamic range triples from $0.6\,\text{V}$ to $2.05\,\text{V}$ |

---

## 2. Voltage Scaling & Headroom Transformation

### 2.1 Headroom Bottlenecks in 1.2V IHP
In the 1.2V baseline, stacking transistors posed severe saturation constraints:
$$V_{DD} - V_{DS,sat\_tail} - V_{GS,input} - V_{DS,sat\_load} \le 1.2\,\text{V} - 0.15\,\text{V} - 0.65\,\text{V} - 0.20\,\text{V} = 0.20\,\text{V}$$
This narrow $200\,\text{mV}$ margin restricted common-mode range to $0.3\,\text{V} - 0.9\,\text{V}$, causing input transistors to be pushed into triode whenever large artifact spikes occurred.

### 2.2 Headroom Expansion at 3.3V SkyWater
Operating at $V_{DDA} = 3.3\,\text{V}$ with thick-oxide transistors:
$$V_{margin} = 3.3\,\text{V} - V_{DS,sat\_tail} - V_{GS,input} - V_{DS,sat\_load}$$
With $V_{GS,input} \approx 0.78\,\text{V} + 0.18\,\text{V} = 0.96\,\text{V}$, $V_{DS,sat\_tail} \approx 0.20\,\text{V}$, and $V_{DS,sat\_load} \approx 0.25\,\text{V}$:
$$V_{margin} = 3.3\,\text{V} - 0.20\,\text{V} - 0.96\,\text{V} - 0.25\,\text{V} = 1.89\,\text{V}$$
This provides nearly **$1.9\,\text{V}$ of additional linear voltage swing**, enabling the input common-mode range to span from $0.75\,\text{V}$ up to $2.80\,\text{V}$.

---

## 3. Device Mapping and Sizing Rules

### 3.1 Transistor Translation Dictionary

```text
================================================================================
IHP SG13G2 (1.2V)                 SkyWater SKY130 (3.3V)
Device Symbol / Model             Device Symbol / Model
--------------------------------------------------------------------------------
sg13_lv_nmos                     --> sky130_fd_pr__nfet_g5v0d10v5
sg13_lv_pmos                     --> sky130_fd_pr__pfet_g5v0d10v5
L_min = 0.13 um                  --> L_min = 0.50 um (Analog selected: 0.8 - 1.0 um)
Supply: VDD = 1.2V               --> Supply: VDDA = 3.3V
Ground: VSS = 0.0V               --> Ground: VSSA = 0.0V
Thin gate oxide (2.4 nm)         --> Thick gate oxide (12.5 nm)
================================================================================
```

### 3.2 Sizing Adaptations:
1. **Differential Pair**:
   - In IHP: $W/L = 5.0\,\mu\text{m} / 0.5\,\mu\text{m}$ ($Area = 2.5\,\mu\text{m}^2$).
   - In SKY130: Sized up to $W/L = 10.0\,\mu\text{m} / 1.0\,\mu\text{m}$ ($Area = 10.0\,\mu\text{m}^2$). The $4\times$ increase in gate area suppresses Pelgrom threshold mismatch and $1/f$ flicker noise.
2. **Decision Circuit (Regenerative Latch)**:
   - In IHP: Simple inverter/static load.
   - In SKY130: Cross-coupled PMOS pair ($W = 3.0\,\mu\text{m}$) in parallel with diode-connected PMOS ($W = 4.0\,\mu\text{m}$). This ratio $\alpha = 3/4 = 0.75$ establishes clean $15.2\,\text{mV}$ hysteresis:
     $$\Delta V_H = 2 \sqrt{\frac{2 I_{tail}}{\beta_{input}}} \cdot \frac{\sqrt{\alpha} - 1}{\sqrt{1 + \alpha}} \approx 15.2\,\text{mV}$$
3. **Buffer & Logic Combiner**:
   - In IHP: Standard digital cell `sg13cmos5l_and2_2` and `inv_16`.
   - In SKY130: Custom thick-oxide static CMOS NAND2 + Inverter sized with $W_P = 4.0-8.0\,\mu\text{m}$ and $W_N = 2.0-4.0\,\mu\text{m}$ at $L = 0.5\,\mu\text{m}$, ensuring rail-to-rail digital drive capability up to $C_L = 5.0\,\text{pF}$.

---

## 4. Layout & Physical Design Migration

1. **Floorplan Compatibility**:
   - Preserves the standard Chipalooza `tiny` slot footprint ($200\,\mu\text{m} \times 200\,\mu\text{m}$, total area $0.040\,\text{mm}^2$).
2. **Layer Mapping**:
   - IHP: Metal layers `TopMetal1`, `Metal5`, `Metal4`, `Metal3`, `Metal2`, `Metal1`.
   - SKY130: Standard 5-metal stack `m5`, `m4`, `m3`, `m2`, `m1`, and local interconnect `li`.
   - Power distribution: Strapped in `m3` and `m4` grids; input and output signal lines routed in `m1` and `m2` with ground shielding.
3. **DRC / LVS Sign-Off**:
   - Thick oxide mask (`hvox` layer 75/20) placed over all active transistor regions to ensure clean DRC verification against `sky130A_mr.drc`.
