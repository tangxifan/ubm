<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# opencores_i2c: context

## What it is

WISHBONE revB.2 I2C master controller (OpenCores i2c). From opencores (https://opencores.org/projects/i2c). The RTL is copied unchanged; the license is `LicenseRef-opencores-herveille`. The top module is `i2c_master_top`, among 3 RTL files.

## Interface

Clock: `wb_clk_i`.
Reset: `wb_rst_i`, `arst_i`.
Inputs: `wb_adr_i`, `wb_dat_i`, `wb_we_i`, `wb_stb_i`, `wb_cyc_i`, `scl_pad_i`, `sda_pad_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `wb_inta_o`, `scl_pad_o`, `scl_padoen_o`, `sda_pad_o`, `sda_padoen_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s i2c_master_top -I rtl rtl/i2c_master_bit_ctrl.v rtl/i2c_master_byte_ctrl.v rtl/i2c_master_top.v
```
The testbench `tst_bench_top` did not compile with Icarus Verilog when this directory was made.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/opencores_i2c.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
