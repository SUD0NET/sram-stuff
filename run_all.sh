#!/bin/sh
set -e
echo "Generating SRAM views"
mkdir -p views
uv run scripts/gen_views.py

echo "Generating core verilog file"
uv run scripts/gen_verilog.py

cd template

echo
echo "Removing previous runs"
rm -fr librelane/runs

echo
echo "Running LibreLane for 3.3V design with regular design rules"
echo
make librelane-klayoutdrc LIBRELANE_CONFIG_YAML:=librelane/config_TestChip.yaml

echo
echo "Running LibreLane for 3.3V design with SRAM design rules"
echo
make librelane-klayoutdrc LIBRELANE_CONFIG_YAML:=librelane/config_TestChipR.yaml

echo
echo "Running LibreLane for 5V design"
echo
make librelane-klayoutdrc LIBRELANE_CONFIG_YAML:=librelane/config_TestChip5V.yaml

echo
echo "Here are the GDS outputs"
ls -l librelane/runs/*/final/gds/*.gds
