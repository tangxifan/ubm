<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# arm_core: context

## What it is

ARM-compatible 32-bit processor core (OpenCores Amber, a25 variant). One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/arm_core.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 19 modules; the top is `arm_core`. License: `LGPL-2.1-or-later`.

## Interface

Clock: `i_clk`.
Inputs: `i_irq`, `i_firq`, `i_system_rdy`, `i_wb_dat`, `i_wb_ack`, `i_wb_err`.
Outputs: `o_wb_adr`, `o_wb_sel`, `o_wb_we`, `o_wb_dat`, `o_wb_cyc`, `o_wb_stb`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2012 -t null -s arm_core rtl/arm_core.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/arm_core.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
