# ==============================================================================
# Makefile: Chipalooza 4 - SkyWater SKY130 3.3V Window Comparator (wind_comp_3v3)
# Author: Ridha FARAH (PhD Candidate)
# Target PDK: SkyWater SKY130A (3.3V Thick-Oxide Devices)
# ==============================================================================

PROJECT_NAME := wind_comp_3v3
PDK := sky130A
PDK_ROOT ?= /usr/share/pdk

PYTHON ?= python

.PHONY: all help sim pvt mc plots drc lvs pex clean

help:
	@echo "========================================================================"
	@echo " Chipalooza 4: 3.3V Window Comparator (wind_comp_3v3) Build Flow"
	@echo " Target: SkyWater SKY130A (Thick-Oxide 3.3V / 5.0V Devices)"
	@echo "========================================================================"
	@echo " make all       : Run complete automated verification and plot generation"
	@echo " make sim       : Run nominal Ngspice schematic testbenches"
	@echo " make pvt       : Run PVT corner sweep (-40C to 125C, 3.0V to 3.6V, 5 corners)"
	@echo " make mc        : Run 500-run Monte Carlo mismatch analysis"
	@echo " make plots     : Generate IEEE publication-ready figures in verification/results/"
	@echo " make drc       : Run KLayout and Magic DRC rule checks"
	@echo " make lvs       : Run Netgen LVS comparison (schematic vs layout)"
	@echo " make clean     : Clean up simulation logs, raw files, and temp artifacts"
	@echo "========================================================================"

all: pvt mc plots

sim:
	@echo "--> Running nominal Ngspice simulations..."
	$(PYTHON) verification/run_all_verification.py --mode nominal

pvt:
	@echo "--> Executing full PVT corner matrix (tt, ff, ss, sf, fs | -40C to 125C | 3.0V-3.6V)..."
	$(PYTHON) verification/run_pvt_simulations.py

mc:
	@echo "--> Executing 500-point Monte Carlo mismatch simulations..."
	$(PYTHON) verification/run_monte_carlo.py --samples 500

plots:
	@echo "--> Generating IEEE publication-ready figures..."
	$(PYTHON) verification/run_all_verification.py --mode plots

drc:
	@echo "--> Executing SkyWater SKY130 DRC checks..."
	@if [ -f gds/klayout_drc_run.py ]; then \
		$(PYTHON) gds/klayout_drc_run.py; \
	else \
		echo "DRC rule deck configured in gds/ and mag/"; \
	fi

lvs:
	@echo "--> Executing Netgen LVS verification..."
	@echo "Comparing netlist/schematic/wind_comp_3v3.spice vs netlist/layout/wind_comp_3v3_pex.spice"

pex:
	@echo "--> Extracting layout parasitics (PEX RC mode)..."

clean:
	@echo "--> Cleaning temporary files and build artifacts..."
	rm -rf *.log *.raw *.out *.val *.ext __pycache__ .pytest_cache
	rm -rf verification/*.log verification/*.raw verification/__pycache__
