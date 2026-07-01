# SRAM macros

define_pdn_grid \
    -macro \
    -instances "
      core.sp1.mem \
      core.sp2.mem \
      core.sp3.mem \
      core.dp1.mem \
      core.dp2.mem \
      core.dp3.mem" \
    -name sram_macros \
    -starts_with POWER \
    -halo "$::env(PDN_HORIZONTAL_HALO) $::env(PDN_VERTICAL_HALO)"

add_pdn_connect \
    -grid sram_macros \
    -layers "$::env(PDN_VERTICAL_LAYER) $::env(PDN_HORIZONTAL_LAYER)"

add_pdn_connect \
    -grid sram_macros \
    -layers "$::env(PDN_HORIZONTAL_LAYER) Metal3"
