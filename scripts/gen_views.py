#!/bin/env python3
# SPDX-License-Identifier: Apache-2.0
from textwrap import dedent

from pdkmaster.io.klayout import merge, export2db

from c4m.pdk.gf180mcu import (
    Library, gds_layers, SPSRAMFactory, DPSRAMFactory, SPSRAM5V0Factory, DPSRAM5V0Factory,
)


#
print("Generating 3.3V views with regular design rules")
#

memlib = Library(name="TestChip_Blocks")

# SP
_fab = SPSRAMFactory(lib=memlib)
sp1 = _fab.block(words=128, word_size=8, we_size=1, cell_name="Block_128x8")
sp2 = _fab.block(words=256, word_size=16, we_size=2, cell_name="Block_256x16")
sp3 = _fab.block(words=512, word_size=32, we_size=4, cell_name="Block_512x32")

# DP
_fab = DPSRAMFactory(lib=memlib)
dp1 = _fab.block(words=128, word_size=8, we_size=1, cell_name="Block_128x8")
dp2 = _fab.block(words=256, word_size=16, we_size=2, cell_name="Block_256x16")
dp3 = _fab.block(words=512, word_size=32, we_size=4, cell_name="Block_512x32")

cells = (sp1, sp2, sp3, dp1, dp2, dp3)
sps = (sp1, sp2, sp3)

# Merge all shapes using klayout, be sure all layouts are generated first
sp1.layout
sp2.layout
sp3.layout
dp1.layout
dp2.layout
dp3.layout
merge(memlib)

# Export to klayout
kldb = export2db(
    memlib, gds_layers=gds_layers,
    add_pin_label=True,
)
kldb.write(f"views/{memlib.name}.gds")

with open(f"views/{memlib.name}.lef", "w") as f:
    f.write(
        dedent(
            f"""
            VERSION 5.7 ;
            NOWIREEXTENSIONATPIN ON ;
            DIVIDERCHAR "/" ;
            BUSBITCHARS "[]" ;

            """[1:]
        ) + "\n".join(
        cell.lef(header=False, input_gate_area=0.4928) for cell in cells
    ))

with open(f"views/{memlib.name}.v", "w") as f:
    f.write("\n".join(
        cell.verilog() for cell in cells
    ))


#
print("Generating 3.3V views with SRAM design rules")
#

memlib = Library(name="TestChipR_Blocks")

# SP
_fab = SPSRAMFactory(lib=memlib, sram_rules=True, name_prefix="SP6TR")
sp1 = _fab.block(words=128, word_size=8, we_size=1, cell_name="Block_128x8")
sp2 = _fab.block(words=256, word_size=16, we_size=2, cell_name="Block_256x16")
sp3 = _fab.block(words=512, word_size=32, we_size=4, cell_name="Block_512x32")

# DP
_fab = DPSRAMFactory(lib=memlib, sram_rules=True, name_prefix="DP8TR")
dp1 = _fab.block(words=128, word_size=8, we_size=1, cell_name="Block_128x8")
dp2 = _fab.block(words=256, word_size=16, we_size=2, cell_name="Block_256x16")
dp3 = _fab.block(words=512, word_size=32, we_size=4, cell_name="Block_512x32")

cells = (sp1, sp2, sp3, dp1, dp2, dp3)
sps = (sp1, sp2, sp3)

# Merge all shapes using klayout, be sure all layouts are generated first
sp1.layout
sp2.layout
sp3.layout
dp1.layout
dp2.layout
dp3.layout
merge(memlib)

# Export to klayout
kldb = export2db(
    memlib, gds_layers=gds_layers,
    add_pin_label=True,
)
kldb.write(f"views/{memlib.name}.gds")

with open(f"views/{memlib.name}.lef", "w") as f:
    f.write(
        dedent(
            f"""
            VERSION 5.7 ;
            NOWIREEXTENSIONATPIN ON ;
            DIVIDERCHAR "/" ;
            BUSBITCHARS "[]" ;

            """[1:]
        ) + "\n".join(
        cell.lef(header=False, input_gate_area=0.4928) for cell in cells
    ))

with open(f"views/{memlib.name}.v", "w") as f:
    f.write("\n".join(
        cell.verilog() for cell in cells
    ))


#
print("Generating 5V views")
#

memlib = Library(name="TestChip5V_Blocks")

# SP
_fab = SPSRAM5V0Factory(lib=memlib)
sp1 = _fab.block(words=128, word_size=8, we_size=1, cell_name="Block_128x8")
sp2 = _fab.block(words=256, word_size=16, we_size=2, cell_name="Block_256x16")
sp3 = _fab.block(words=512, word_size=32, we_size=4, cell_name="Block_512x32")

# DP
_fab = DPSRAM5V0Factory(lib=memlib)
dp1 = _fab.block(words=128, word_size=8, we_size=1, cell_name="Block_128x8")
dp2 = _fab.block(words=256, word_size=16, we_size=2, cell_name="Block_256x16")
dp3 = _fab.block(words=512, word_size=32, we_size=4, cell_name="Block_512x32")

cells = (sp1, sp2, sp3, dp1, dp2, dp3)
sps = (sp1, sp2, sp3)

# Merge all shapes using klayout, be sure all layouts are generated first
sp1.layout
sp2.layout
sp3.layout
dp1.layout
dp2.layout
dp3.layout
merge(memlib)

# Export to klayout
kldb = export2db(
    memlib, gds_layers=gds_layers,
    add_pin_label=True,
)
kldb.write(f"views/{memlib.name}.gds")

with open(f"views/{memlib.name}.lef", "w") as f:
    f.write(
        dedent(
            f"""
            VERSION 5.7 ;
            NOWIREEXTENSIONATPIN ON ;
            DIVIDERCHAR "/" ;
            BUSBITCHARS "[]" ;

            """[1:]
        ) + "\n".join(
        cell.lef(header=False, input_gate_area=0.4928) for cell in cells
    ))

with open(f"views/{memlib.name}.v", "w") as f:
    f.write("\n".join(
        cell.verilog() for cell in cells
    ))
