#!/usr/bin/env bash
TB_PATH="$1"
SIM_DIR="$(dirname "$TB_PATH")"
export SPICE_USERINIT_DIR="$SIM_DIR"
cd "$SIM_DIR" || exit 1
echo "=== Running ngspice_parallel_mc.py on: $TB_PATH ==="
python3 /foss/designs/skills/SKY130_Wind_Comp_3V3/testbenches/ngspice_parallel_mc.py "$TB_PATH"
RC=$?
echo ""
echo "=== Finished with exit code $RC (Press Enter to close) ==="
read -r _
exit $RC
