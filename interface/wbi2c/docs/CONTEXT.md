<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# wbi2c: context

## What it is

Wishbone-controlled I2C master (ZipCPU wbi2c). From github (https://github.com/ZipCPU/wbi2c), revision `2bca73c89ae0076b65a3e4570a6d8a7976a1cb0e`. The RTL is copied unchanged; the license is `GPL-3.0-or-later`. The top module is `wbi2cmaster`, among 14 RTL files.

## Interface

Clock: `i_clk`.
Reset: `i_reset`.
Inputs: `i_wb_cyc`, `i_wb_stb`, `i_wb_we`, `i_wb_addr`, `i_wb_data`, `i_wb_sel`, `i_i2c_scl`, `i_i2c_sda`.
Outputs: `o_wb_stall`, `o_wb_ack`, `o_wb_data`, `o_i2c_scl`, `o_i2c_sda`, `o_int`, `o_dbg`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL was not compiled with Icarus Verilog when this directory was made (it did not compile, or needs files that this directory does not hold).
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- wbi2cslave has the parameter INITIAL_MEM that names a file for $readmemh; the file is listed as extra_files because the top does not instantiate wbi2cslave, and check cannot follow that read.
- `constraints/wbi2c.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
