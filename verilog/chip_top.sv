// SPDX-FileCopyrightText: © 2025 Project Template Contributors
// SPDX-License-Identifier: Apache-2.0

`default_nettype none

module chip_top (
    `ifdef USE_POWER_PINS
    inout wire VDD,
    inout wire VSS,
    inout wire DVDD,
    inout wire DVSS,
    `endif

    input wire [8:0] a_pad,
    input wire [15:0] d_pad,
    input wire [3:0] we_pad,
    output wire [15:0] q_pad,
    input wire [3:0] q_idx_pad,
    input wire clk_sp_pad,
    input wire clk1_dp_pad,
    input wire clk2_dp_pad,
    input wire d32h_clk_pad,
    input wire port2_clk_pad
);
    assign VDD = DVDD;
    assign VSS = DVSS;

    wire [8:0] a;
    wire [15:0] d;
    wire [3:0] we;
    wire [15:0] q;
    wire [3:0] q_idx;
    wire clk_sp;
    wire clk1_dp;
    wire clk2_dp;
    wire d32h_clk;
    wire port2_clk;

    // We will use a half slot
    `define NUM_DVDD_PADS 9
    `define NUM_DVSS_PADS 9

    // Power/ground pad instances
    generate
    for (genvar i=0; i<`NUM_DVDD_PADS; i++) begin : dvdd_pads
        (* keep *)
        gf180mcu_fd_io__dvdd pad (
            `ifdef USE_POWER_PINS
            .DVDD   (DVDD),
            .DVSS   (DVSS),
            .VDD    (VDD),
            .VSS    (VSS)
            `endif
        );
    end
    for (genvar i=0; i<`NUM_DVSS_PADS; i++) begin : dvss_pads
        (* keep *)
        gf180mcu_fd_io__dvss pad (
            `ifdef USE_POWER_PINS
            .DVDD   (DVDD),
            .DVSS   (DVSS),
            .VDD    (VDD),
            .VSS    (VSS)
            `endif
        );
    end
    endgenerate

    // clocks using Schmitt trigger
    (* keep *)
    gf180mcu_fd_io__in_s d32h_clk_iopad (
        `ifdef USE_POWER_PINS
        .DVDD   (DVDD),
        .DVSS   (DVSS),
        .VDD    (VDD),
        .VSS    (VSS),
        `endif
    
        .Y      (d32h_clk),
        .PAD    (d32h_clk_pad),
        
        .PU     (1'b0),
        .PD     (1'b0)
    );
    (* keep *)
    gf180mcu_fd_io__in_s port2_clk_iopad (
        `ifdef USE_POWER_PINS
        .DVDD   (DVDD),
        .DVSS   (DVSS),
        .VDD    (VDD),
        .VSS    (VSS),
        `endif
    
        .Y      (port2_clk),
        .PAD    (port2_clk_pad),
        
        .PU     (1'b0),
        .PD     (1'b0)
    );
    (* keep *)
    gf180mcu_fd_io__in_s clk_sp_iopad (
        `ifdef USE_POWER_PINS
        .DVDD   (DVDD),
        .DVSS   (DVSS),
        .VDD    (VDD),
        .VSS    (VSS),
        `endif
    
        .Y      (clk_sp),
        .PAD    (clk_sp_pad),
    
        .PU     (1'b0),
        .PD     (1'b1)
    );
    (* keep *)
    gf180mcu_fd_io__in_s clk1_dp_iopad (
        `ifdef USE_POWER_PINS
        .DVDD   (DVDD),
        .DVSS   (DVSS),
        .VDD    (VDD),
        .VSS    (VSS),
        `endif
    
        .Y      (clk1_dp),
        .PAD    (clk1_dp_pad),
    
        .PU     (1'b0),
        .PD     (1'b1)
    );
    (* keep *)
    gf180mcu_fd_io__in_s clk2_dp_iopad (
        `ifdef USE_POWER_PINS
        .DVDD   (DVDD),
        .DVSS   (DVSS),
        .VDD    (VDD),
        .VSS    (VSS),
        `endif
    
        .Y      (clk2_dp),
        .PAD    (clk2_dp_pad),
    
        .PU     (1'b0),
        .PD     (1'b1)
    );

    // inputs
    generate
    for (genvar i=0; i<$size(a); i++) begin : a_pads
        (* keep *)
        gf180mcu_fd_io__in_c pad (
            `ifdef USE_POWER_PINS
            .DVDD   (DVDD),
            .DVSS   (DVSS),
            .VDD    (VDD),
            .VSS    (VSS),
            `endif
        
            .Y      (a[i]),
            .PAD    (a_pad[i]),
        
            .PU     (1'b0),
            .PD     (1'b1)
        );
    end
    endgenerate

    generate
    for (genvar i=0; i<$size(d); i++) begin : d_pads
        (* keep *)
        gf180mcu_fd_io__in_c pad (
            `ifdef USE_POWER_PINS
            .DVDD   (DVDD),
            .DVSS   (DVSS),
            .VDD    (VDD),
            .VSS    (VSS),
            `endif
        
            .Y      (d[i]),
            .PAD    (d_pad[i]),
        
            .PU     (1'b0),
            .PD     (1'b1)
        );
    end
    endgenerate

    generate
    for (genvar i=0; i<$size(we); i++) begin : we_pads
        (* keep *)
        gf180mcu_fd_io__in_c pad (
            `ifdef USE_POWER_PINS
            .DVDD   (DVDD),
            .DVSS   (DVSS),
            .VDD    (VDD),
            .VSS    (VSS),
            `endif
        
            .Y      (we[i]),
            .PAD    (we_pad[i]),
        
            .PU     (1'b0),
            .PD     (1'b1)
        );
    end
    endgenerate

    generate
    for (genvar i=0; i<$size(q_idx); i++) begin : q_idx_pads
        (* keep *)
        gf180mcu_fd_io__in_c pad (
            `ifdef USE_POWER_PINS
            .DVDD   (DVDD),
            .DVSS   (DVSS),
            .VDD    (VDD),
            .VSS    (VSS),
            `endif
        
            .Y      (q_idx[i]),
            .PAD    (q_idx_pad[i]),
        
            .PU     (1'b0),
            .PD     (1'b1)
        );
    end
    endgenerate

    // outputs using bidirectional pads
    generate
    for (genvar i=0; i<$size(q); i++) begin : q_pads
        (* keep *)
        gf180mcu_fd_io__bi_24t pad (
            `ifdef USE_POWER_PINS
            .DVDD   (DVDD),
            .DVSS   (DVSS),
            .VDD    (VDD),
            .VSS    (VSS),
            `endif
        
            .A      (q[i]),
            .OE     (1'b1),
            .Y      (/* unconnected */),
            .PAD    (q_pad[i]),
            
            .CS     (1'b0),
            .SL     (1'b0),
            .IE     (1'b0),

            .PU     (1'b0),
            .PD     (1'b0)
        );
    end
    endgenerate

    TestChip core (
        .a(a),
        .d(d),
        .we(we),
        .q(q),
        .q_idx(q_idx),
        .clk_sp(clk_sp),
        .clk1_dp(clk1_dp),
        .clk2_dp(clk2_dp),
        .d32h_clk(d32h_clk),
        .d32h_rst(1'b0),
        .port2_clk(port2_clk),
        .port2_rst(1'b0)
    );

    // Do not remove, necessary for tapeout
    (* keep *) gf180mcu_ws_ip__qrcode_id qrcode_id ();
    (* keep *) gf180mcu_ws_ip__shuttle_id shuttle_id ();
    (* keep *) gf180mcu_ws_ip__project_id project_id ();
    (* keep *) gf180mcu_ws_ip__marker marker ();
    
    // wafer.space logo - can be removed if desired
    (* keep *) gf180mcu_ws_ip__logo wafer_space_logo ();

endmodule

`default_nettype wire
