<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# bgm: context

## What it is

Monte Carlo simulation of a financial computation (interest-rate model). One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/bgm.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 18 modules; the top is `bgm`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `clock`.
Reset: `reset`.
Inputs: `sigma_a`, `sigma_b`, `sigma_c`, `Fn`, `dw_x`, `dw_y`, `dw_z`, `dt`.
Outputs: `Fn_out`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s bgm rtl/bgm.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/bgm.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
