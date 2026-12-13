<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# wb_rs232_syscon: context

## What it is

RS-232 to Wishbone bridge and system controller. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `LGPL-2.1-or-later`. The top module is `rs232_syscon`, among 3 RTL files.

## Interface

Clock: `clk_i`.
Reset: `reset_i`, `rst_o`.
Inputs: `ack_i`, `err_i`, `master_bg_i`, `master_adr_i`, `master_stb_i`, `master_we_i`, `rs232_rxd_i`.
Outputs: `rst_o`, `master_br_o`, `stb_o`, `cyc_o`, `adr_o`, `we_o`, `rs232_txd_o`.
Inouts: `dat_io`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL was not compiled with Icarus Verilog when this directory was made (it did not compile, or needs files that this directory does not hold).
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/wb_rs232_syscon.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
