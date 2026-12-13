<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# diffeq1: context

## What it is

Differential-equation solver, first version. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/diffeq1.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 1 module; the top is `diffeq_paj_convert`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `clk`.
Reset: `reset`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s diffeq_paj_convert rtl/diffeq1.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/diffeq1.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
