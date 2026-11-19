# Magic VLSI execution script for Chipalooza 4: wind_comp_3v3
# Technology: SkyWater SKY130A (sky130A.tech)
# Flow: Layout loading, DRC sign-off, extraction, and PEX netlisting

crashbackups stop
drc euclidean on
drc off

puts "==> Loading tech: sky130A"
tech load $::env(PDK_ROOT)/sky130A/libs.tech/magic/sky130A.tech

puts "==> Reading GDSII / MAG file"
gds readonly true
gds rescale true
gds read gds/wind_comp_3v3.gds

load wind_comp_3v3
select top cell

puts "==> Running DRC check..."
drc on
drc check
set drc_count [drc list count total]
puts "Total DRC violations: $drc_count"

puts "==> Extracting layout..."
extract all
ext2sim labels on
ext2sim
extresist tolerance 10
extresist
ext2spice lvs
ext2spice cthresh 0.01 fF
ext2spice rthresh 10 ohm
ext2spice -o netlist/layout/wind_comp_3v3_magic_extracted.spice
ext2spice

puts "==> Magic extraction complete."
exit
