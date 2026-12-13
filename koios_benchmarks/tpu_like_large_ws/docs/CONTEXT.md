<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# tpu_like_large_ws: context

## What it is

TPU-like systolic array, large, weight-stationary. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/tpu_like.large.ws.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 18 modules; the top is `top`. License: `MIT`.

## Interface

Clock: `clk`, `clk_mem`.
Reset: `reset`, `resetn`.
Inputs: `PADDR`, `PWRITE`, `PSEL`, `PENABLE`, `PWDATA`, `bram_addr_a_ext`, `bram_wdata_a_ext`, `bram_we_a_ext`, `bram_addr_b_ext`, `bram_wdata_b_ext` and 1 more.
Outputs: `PRDATA`, `PREADY`, `bram_rdata_a_ext`, `bram_rdata_b_ext`.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s top rtl/tpu_like.large.ws.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/tpu_like_large_ws.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
