#!/usr/bin/env bash
set -u
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TB_PATH="$1"
SIM_DIR="$(dirname "$TB_PATH")"
export SPICE_USERINIT_DIR="$SIM_DIR"
mkdir -p "$SIM_DIR" "$(dirname "$SIM_DIR")/plots"
cd "$SIM_DIR" || exit 1
echo "=== Running ngspice_parallel_mc.py on: $TB_PATH ==="
python3 "$SCRIPT_DIR/ngspice_parallel_mc.py" "$TB_PATH"
RC=$?
echo ""
echo "=== Finished with exit code $RC (Press Enter to close) ==="
read -r _
exit $RC
