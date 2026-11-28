#!/bin/sh
set -e
echo "Generating SRAM views"
mkdir -p views
uv run scripts/gen_views.py

echo "Generating core verilog file"
uv run scripts/gen_verilog.py

echo "Here are the GDS outputs"
ls -l views
ls -l verilog
