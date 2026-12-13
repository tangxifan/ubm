<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# rtcclock: context

## What it is

Wishbone-controlled real-time clock with alarm, count-down timer, stopwatch and variable time frequency. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `GPL-3.0-or-later`. The top module is `rtcclock`, among 5 RTL files.

## Interface

Clock: `i_clk`.
Inputs: `i_wb_cyc`, `i_wb_stb`, `i_wb_we`, `i_wb_addr`, `i_wb_data`, `i_hack`.
Outputs: `o_data`, `o_sseg`, `o_led`, `o_interrupt`, `o_ppd`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s rtcclock rtl/hexmap.v rtl/rtcclock.v rtl/rtcdate.v rtl/rtcgps.v rtl/rtclight.v
```
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/rtcclock.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
