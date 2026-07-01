#!/bin/sh
echo "Generating SRAM views"
mkdir -p views
uv run scripts/gen_views.py

echo "Generating core verilog file"
uv run scripts/gen_verilog.py

cd template
make librelane-klayoutdrc LIBRELANE_CONFIG_YAML:=librelane/config_TestChip.yaml
