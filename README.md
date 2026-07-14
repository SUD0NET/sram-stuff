# Testchips for Arrakeen's memory generator

This repo contains code for generating a test chip with SRAM blocks to test functionality. Currently target technology is gf180mcu.

To reproduce the test chip design, you need to have `uv` and `nix` installed. Then do the following commands:

 * cd template
 * nix-shell
 * cd ..
 * uv run ./run_all.sh

The template folder is a subtree merge from https://github.com/wafer-space/gf180mcu-project-template
