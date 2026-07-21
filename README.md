# Testchips for Arrakeen's memory generator

This repo contains code for generating a test chip with SRAM blocks to test functionality. Currently target technology is gf180mcu. This is version 0.3 and corresponds with the state of the repo for the G802 tape-out of wafer.space from July 2026.

To reproduce the test chip design, you need to have `uv` and `nix` installed. Then do the following commands:

 * cd template
 * nix-shell
 * cd ..
 * ./run_all.sh

After the runs have finished you can find the gds files in `./template/librelane/runs/*/final/gds` with a different subdirectory for each of the designs: 3.3V with regulater design rules, 3.3V with SRAM design rules and 5.5V.

The template folder is a subtree merge from https://github.com/wafer-space/gf180mcu-project-template
