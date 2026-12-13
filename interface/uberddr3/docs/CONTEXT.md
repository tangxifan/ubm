<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# uberddr3: context

## What it is

DDR3 memory controller (UberDDR3). From github (https://github.com/AngeloJacobo/UberDDR3). The RTL is copied unchanged; the license is `GPL-3.0-or-later`. The top module is `ddr3_top`, among 3 RTL files.

## Interface

Clock: `i_controller_clk`, `i_ddr3_clk`, `i_ref_clk`, `o_ddr3_clk_p`, `o_ddr3_clk_n`.
Reset: `i_rst_n`, `o_ddr3_reset_n`.
Inputs: `i_ddr3_clk_90`, `i_wb_cyc`, `i_wb_stb`, `i_wb_we`, `i_wb_addr`, `i_wb_data`, `i_wb_sel`, `i_aux`, `i_wb2_cyc`, `i_wb2_stb`, `i_wb2_we`, `i_wb2_addr` and 3 more.
Outputs: `o_wb_stall`, `o_wb_ack`, `o_wb_err`, `o_wb_data`, `o_aux`, `o_wb2_stall`, `o_wb2_ack`, `o_wb2_data`, `o_ddr3_clk_p`, `o_ddr3_clk_n`, `o_ddr3_reset_n`, `o_ddr3_cke` and 11 more.
Inouts: `io_ddr3_dq`, `io_ddr3_dqs`, `io_ddr3_dqs_n`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL was not compiled with Icarus Verilog when this directory was made (it did not compile, or needs files that this directory does not hold).
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- ddr3_phy instantiates Xilinx 7-series primitives (OSERDESE2, IDELAYCTRL and others), which Icarus Verilog does not know and a device without them cannot map.
- `constraints/uberddr3.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
