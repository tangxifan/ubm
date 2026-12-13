<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# wbscope: context

## What it is

Wishbone-controlled logic analyzer (scope) core. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `GPL-3.0-or-later`. The top module is `wbscope`, among 3 RTL files.

## Interface

Clock: `i_data_clk`, `i_wb_clk`.
Inputs: `i_ce`, `i_trigger`, `i_data`, `i_wb_cyc`, `i_wb_stb`, `i_wb_we`, `i_wb_addr`, `i_wb_data`.
Outputs: `o_wb_ack`, `o_wb_stall`, `o_wb_data`, `o_interrupt`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s wbscope rtl/axi4lscope.v rtl/wbscopc.v rtl/wbscope.v
```
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/wbscope.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
