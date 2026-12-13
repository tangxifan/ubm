<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# stereovision1: context

## What it is

Stereo vision computation, chip 1. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/stereovision1.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 16 modules; the top is `sv_chip1_hierarchy_no_mem`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `tm3_clk_v0`.
Reset: `rst`.
Inputs: `offchip_sram_data_in`.
Outputs: `q`, `offchip_sram_addr`, `offchip_sram_data_out`, `offchip_sram_we`, `offchip_sram_oe`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s sv_chip1_hierarchy_no_mem rtl/stereovision1.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/stereovision1.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
