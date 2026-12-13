<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# stereovision3: context

## What it is

Stereo vision computation, chip 3. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/stereovision3.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 1 module; the top is `sv_chip3_hierarchy_no_mem`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `tm3_clk_v0`, `tm3_clk_v2`.
Inputs: `tm3_vidin_llc`, `tm3_vidin_vs`, `tm3_vidin_href`, `tm3_vidin_cref`, `tm3_vidin_rts0`.
Outputs: `tm3_vidin_sda`, `tm3_vidin_scl`, `vidin_new_data`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s sv_chip3_hierarchy_no_mem rtl/stereovision3.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/stereovision3.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
