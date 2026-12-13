<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# stereovision0: context

## What it is

Stereo vision computation, chip 0. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/stereovision0.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 25 modules; the top is `sv_chip0_hierarchy_no_mem`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `tm3_clk_v0`, `tm3_vidout_clock`.
Inputs: `vidin_new_data_fifo`, `offchip_sram_data_in`.
Outputs: `v_nd_s1_left_2to0`, `v_nd_s2_left_2to0`, `v_nd_s4_left_2to0`, `v_nd_s1_right_2to0`, `v_nd_s2_right_2to0`, `v_nd_s4_right_2to0`, `tm3_vidout_clock`, `tm3_vidout_hsync`, `tm3_vidout_vsync`, `tm3_vidout_blank` and 4 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s sv_chip0_hierarchy_no_mem rtl/stereovision0.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/stereovision0.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
