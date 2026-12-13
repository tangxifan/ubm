<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# wbqspiflash: context

## What it is

Wishbone-controlled quad-SPI flash controller. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `GPL-3.0-or-later AND LGPL-3.0-or-later`. The top module is `wbqspiflash`, among 5 RTL files.

## Interface

Clock: `i_clk`.
Inputs: `i_wb_cyc`, `i_wb_data_stb`, `i_wb_ctrl_stb`, `i_wb_we`, `i_wb_addr`, `i_wb_data`, `i_qspi_dat`.
Outputs: `o_wb_ack`, `o_wb_stall`, `o_wb_data`, `o_qspi_sck`, `o_qspi_cs_n`, `o_qspi_mod`, `o_qspi_dat`, `o_interrupt`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s wbqspiflash rtl/eqspiflash.v rtl/flashconfig.v rtl/lleqspi.v rtl/llqspi.v rtl/wbqspiflash.v
```
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- Some files are under the GPL, others under the LGPL (3.0 or later); the license is both.
- `constraints/wbqspiflash.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
