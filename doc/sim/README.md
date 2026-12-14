# WINDCOMP_3v3_Verification_Suite — Master Verification Report (Pre vs. Post-Layout PEX)

- **Technology / PDK:** SkyWater `sky130A` (130 nm CMOS, 3.3 V thick-oxide `g5v0d10v5`)
- **Default Corner:** `tt` (with 45-corner PVT `tt, ss, ff, sf, fs` in Suite 12, 200-run `mc` in Suite 13, and 450-run 9 PVT × 50 MC in Suite 27)
- **Shared Principal Block:** [`principal_block.spice`](./principal_block.spice)
- **Block Hierarchy:** [`blocks_hierarchy.md`](./blocks_hierarchy.md)
- **Pre-Layout Summary:** **0** Pass · **0** Partial · **0** Fail · **27** Pending (awaiting manual schematic capture in `schematic/xschem/`)
- **Post-Layout PEX Summary:** **0** Pass · **0** Partial · **0** Fail · **27** Pending (awaiting manual layout & PEX extraction in `layout/` and `pex/`)

> [!NOTE]
> **Zero Fabrication Policy:** All measured pre-layout and post-layout entries remain `TBD` (`PENDING`) until manual schematic capture (`schematic/xschem/`) and physical layout (`layout/`) are completed and verified with real `ngspice` simulation runs.

## Verification Matrix (All 27 Simulations: Pre-Layout vs. Post-Layout PEX)

| # | Simulation Folder | Target Block | Suite | Target Spec (`3.3 V sky130A`) | Pre-Layout Measured | Post-Layout PEX Measured | Status | Figures | Reports |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :-: | :-: | :--- |
| **01** | `01_dc_transfer_vos_sweep` | `wind_comp_3v3` | Proposal | VOS ≤ ±15 mV (Typ ±5 mV); `VL=1.10 V`, `VH=2.20 V` | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./01_dc_transfer_vos_sweep/pre_layout/README.md) \| [PEX](./01_dc_transfer_vos_sweep/post_layout/README.md) |
| **02** | `02_op_and_prebuffer_ac_gain` | `wind_comp_3v3` | Proposal | AVDC 35–55 dB (Typ 45 dB); report `f3db` | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./02_op_and_prebuffer_ac_gain/pre_layout/README.md) \| [PEX](./02_op_and_prebuffer_ac_gain/post_layout/README.md) |
| **03** | `03_input_common_mode_range` | `wind_comp_3v3` | Proposal | ICMR: `0.75 V` to `VDD − 0.5 V` (`3.0–3.6 V`) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./03_input_common_mode_range/pre_layout/README.md) \| [PEX](./03_input_common_mode_range/post_layout/README.md) |
| **04** | `04_dc_cmrr_sweep` | `wind_comp_3v3` | Proposal | CMRR ≥ 50 dB (Typ 60 dB) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./04_dc_cmrr_sweep/pre_layout/README.md) \| [PEX](./04_dc_cmrr_sweep/post_layout/README.md) |
| **05** | `05_dc_psrr_sweep` | `wind_comp_3v3` | Proposal | PSRR ≥ 40 dB (Typ 50 dB) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./05_dc_psrr_sweep/pre_layout/README.md) \| [PEX](./05_dc_psrr_sweep/post_layout/README.md) |
| **06** | `06_output_logic_voh_vol` | `wind_comp_3v3` | Proposal | VOH ≥ `VDD − 0.1 V` (`3.20 V`), VOL ≤ `0.10 V` | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./06_output_logic_voh_vol/pre_layout/README.md) \| [PEX](./06_output_logic_voh_vol/post_layout/README.md) |
| **07** | `07_propagation_delay_overdrive` | `wind_comp_3v3` | Proposal | tPD ≤ 25 ns @ ±10 mV overdrive (Typ 12 ns) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./07_propagation_delay_overdrive/pre_layout/README.md) \| [PEX](./07_propagation_delay_overdrive/post_layout/README.md) |
| **08** | `08_output_rise_fall_time` | `wind_comp_3v3` | Proposal | tR, tF ≤ 4.0 ns (Typ 2.0 ns, 10%–90%) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./08_output_rise_fall_time/pre_layout/README.md) \| [PEX](./08_output_rise_fall_time/post_layout/README.md) |
| **09** | `09_hysteresis_ramp_sweep` | `wind_comp_3v3` | Proposal | VHYS ≈ 15 mV (if implemented) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./09_hysteresis_ramp_sweep/pre_layout/README.md) \| [PEX](./09_hysteresis_ramp_sweep/post_layout/README.md) |
| **10** | `10_static_power_quiescent_current` | `wind_comp_3v3` | Proposal | PSTAT ≤ 90 µW (Typ 45 µW; IQ ≈ 6 µA/comp) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./10_static_power_quiescent_current/pre_layout/README.md) \| [PEX](./10_static_power_quiescent_current/post_layout/README.md) |
| **11** | `11_dynamic_switching_energy` | `wind_comp_3v3` | Proposal | ESW ≈ CL × VDD² per edge (report once CL set) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./11_dynamic_switching_energy/pre_layout/README.md) \| [PEX](./11_dynamic_switching_energy/post_layout/README.md) |
| **12** | `12_pvt_corner_analysis` | `wind_comp_3v3` | Proposal | Pass across `tt/ss/ff/sf/fs × 3.0–3.6 V × −40..125 °C` | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./12_pvt_corner_analysis/pre_layout/README.md) \| [PEX](./12_pvt_corner_analysis/post_layout/README.md) |
| **13** | `13_monte_carlo_mismatch_process` | `wind_comp_3v3` | Proposal | 3σ VOS ≤ ±15 mV (200–500 runs, `mc`) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./13_monte_carlo_mismatch_process/pre_layout/README.md) \| [PEX](./13_monte_carlo_mismatch_process/post_layout/README.md) |
| **14** | `14_post_layout_pex_verification` | `wind_comp_3v3` | Proposal | ≤ 15% degradation vs. schematic; tPD ≤ 25 ns, PSTAT ≤ 90 µW | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./14_post_layout_pex_verification/pre_layout/README.md) \| [PEX](./14_post_layout_pex_verification/post_layout/README.md) |
| **15** | `15_transistor_intrinsic_speed_ft_gmid` | `wind_comp_3v3` | General | Verify fT, gm/ID (10–20 S/A) & saturation margin | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./15_transistor_intrinsic_speed_ft_gmid/pre_layout/README.md) \| [PEX](./15_transistor_intrinsic_speed_ft_gmid/post_layout/README.md) |
| **16** | `16_prebuffer_ac_bandwidth_slew_rate` | `wind_comp_3v3` | General | Wide UGBW & symmetric SR+ / SR− | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./16_prebuffer_ac_bandwidth_slew_rate/pre_layout/README.md) \| [PEX](./16_prebuffer_ac_bandwidth_slew_rate/post_layout/README.md) |
| **17** | `17_max_toggle_freq_cl_sweep` | `wind_comp_3v3` | General | Full rail-to-rail swing (≥ 90% VDD) across CL & f_in | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./17_max_toggle_freq_cl_sweep/pre_layout/README.md) \| [PEX](./17_max_toggle_freq_cl_sweep/post_layout/README.md) |
| **18** | `18_input_referred_noise` | `wind_comp_3v3` | General | Integrated Vn,rms ≪ VOS (< 1 mVrms) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./18_input_referred_noise/pre_layout/README.md) \| [PEX](./18_input_referred_noise/post_layout/README.md) |
| **19** | `19_transient_kickback_noise` | `wind_comp_3v3` | General | Low glitch @ Rsrc = 10 kΩ (≤ 10 mV peak) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./19_transient_kickback_noise/pre_layout/README.md) \| [PEX](./19_transient_kickback_noise/post_layout/README.md) |
| **20** | `20_ac_frequency_psrr_cmrr` | `wind_comp_3v3` | General | PSRR ≥ 40 dB, CMRR ≥ 50 dB across 1 Hz – 100 MHz | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./20_ac_frequency_psrr_cmrr/pre_layout/README.md) \| [PEX](./20_ac_frequency_psrr_cmrr/post_layout/README.md) |
| **21** | `21_overdrive_recovery_time` | `wind_comp_3v3` | General | Fast recovery from 0 V rail saturation (≤ 50 ns) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./21_overdrive_recovery_time/pre_layout/README.md) \| [PEX](./21_overdrive_recovery_time/post_layout/README.md) |
| **22** | `22_min_window_width_boundary_glitch` | `wind_comp_3v3` | General | Clean pulse down to narrow window (≤ 20 mV); 0 glitches | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./22_min_window_width_boundary_glitch/pre_layout/README.md) \| [PEX](./22_min_window_width_boundary_glitch/post_layout/README.md) |
| **23** | `23_power_up_supply_ramp_startup` | `wind_comp_3v3` | General | Clean monotonic startup (0 → 3.3 V), 0 latchup | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./23_power_up_supply_ramp_startup/pre_layout/README.md) \| [PEX](./23_power_up_supply_ramp_startup/post_layout/README.md) |
| **24** | `24_enable_disable_wakeup_leakage` | `wind_comp_3v3` | General | Fast wake-up (≤ 50 ns) & sub-µA standby leakage | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./24_enable_disable_wakeup_leakage/pre_layout/README.md) \| [PEX](./24_enable_disable_wakeup_leakage/post_layout/README.md) |
| **25** | `25_bias_current_sensitivity_sweep` | `wind_comp_3v3` | General | Robust delay & power across 1 µA – 10 µA bias sweep | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./25_bias_current_sensitivity_sweep/pre_layout/README.md) \| [PEX](./25_bias_current_sensitivity_sweep/post_layout/README.md) |
| **26** | `26_input_leakage_and_cin` | `wind_comp_3v3` | General | Minimal DC leakage (≤ 1 nA) & low Cin @ 1 MHz | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./26_input_leakage_and_cin/pre_layout/README.md) \| [PEX](./26_input_leakage_and_cin/post_layout/README.md) |
| **27** | `27_combined_pvt_mc_worst_case_yield` | `wind_comp_3v3` | General | Yield ≥ 99.7% (3σ) @ 9 PVT × 50 MC (`450 runs`) | `TBD` | `TBD` | **PENDING** | 0 | [Pre](./27_combined_pvt_mc_worst_case_yield/pre_layout/README.md) \| [PEX](./27_combined_pvt_mc_worst_case_yield/post_layout/README.md) |

## Suite 12 — PVT Corner Analysis (45 Corners: Pre-Layout vs. Post-Layout PEX)

- **Planned Conditions:** `tt, ss, ff, sf, fs × 3.0/3.3/3.6 V × −40/27/125 °C` (**45 corners**, executed via `testbenches/ngspice_parallel_mc.py`).
- **Pre-Layout Report:** [`pre_layout/README.md`](./12_pvt_corner_analysis/pre_layout/README.md)
- **Post-Layout PEX Report:** [`post_layout/README.md`](./12_pvt_corner_analysis/post_layout/README.md)

| Parameter | Target Spec | Pre-Layout: Nom / Range (45 Corners) | Pre Pass | Post-Layout PEX: Nom / Range (45 Corners) | PEX Pass |
| :--- | :--- | :--- | :-: | :--- | :-: |
| `VTH_L` | 1.100 V | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |
| `VTH_H` | 2.200 V | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |
| `VOS_L` | ≤ ±15 mV | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |
| `VOS_H` | ≤ ±15 mV | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |
| `win_w` | 1.100 V | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |
| `VOH` | ≥ 2.90 V (`VDD−0.1`) | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |
| `VOL` | ≤ 0.10 V | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |
| `PSTAT` | ≤ 90 µW | `TBD` | `0 / 45 (PENDING)` | `TBD` | `0 / 45 (PENDING)` |

## Suite 13 — Monte Carlo Mismatch & Process (200 Runs: Pre-Layout vs. Post-Layout PEX)

- **Planned Conditions:** `mc` (`sky130.lib.spice`), `3.30 V`, `27 °C`, **200 runs** (`testbenches/ngspice_parallel_mc.py`).
- **Pre-Layout Report:** [`pre_layout/README.md`](./13_monte_carlo_mismatch_process/pre_layout/README.md)
- **Post-Layout PEX Report:** [`post_layout/README.md`](./13_monte_carlo_mismatch_process/post_layout/README.md)

| Parameter | Target Spec | Min | Mean (µ) | Std Dev (σ) | 3σ Spread | Max | Pass Rate | Status |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `VOS_L` | ≤ ±15 mV (3σ) | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `0 / 200` | **PENDING** |
| `VOS_H` | ≤ ±15 mV (3σ) | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `0 / 200` | **PENDING** |
| `VOH` | ≥ 3.20 V | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `0 / 200` | **PENDING** |
| `VOL` | ≤ 0.10 V | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `0 / 200` | **PENDING** |
| `PSTAT` | ≤ 90 µW | `TBD` | `TBD` | `TBD` | `TBD` | `TBD` | `0 / 200` | **PENDING** |
| **MC Yield** | ≥ 99.7% (3σ) | — | — | — | — | — | `0 / 200` | **PENDING** |

## Suite 27 — Combined PVT + Monte Carlo Worst-Case Yield (450 Runs Each: Pre vs. PEX)

- **Planned Conditions:** `mc × (−40 / 27 / 125 °C) × (3.0 / 3.3 / 3.6 V) × 50 MC` = **450 runs** each (`testbenches/ngspice_parallel_mc.py`).
- **Pre-Layout Report:** [`pre_layout/README.md`](./27_combined_pvt_mc_worst_case_yield/pre_layout/README.md)
- **Post-Layout PEX Report:** [`post_layout/README.md`](./27_combined_pvt_mc_worst_case_yield/post_layout/README.md)

| Metric | Target Spec | Pre-Layout (Mean / 3σ / Range) | Pre Pass | Post-Layout PEX (Mean / 3σ / Range) | PEX Pass |
| :--- | :--- | :--- | :-: | :--- | :-: |
| `VOS_L` | ≤ ±15 mV (3σ) | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `VOS_H` | ≤ ±15 mV (3σ) | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `VOH` | ≥ 2.90 V | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `VOL` | ≤ 0.10 V | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| `PSTAT` | ≤ 90 µW | `TBD` | `0 / 450` | `TBD` | `0 / 450` |
| **Combined Yield** | ≥ 99.7% (3σ) | `TBD` | `PENDING` | `TBD` | `PENDING` |
