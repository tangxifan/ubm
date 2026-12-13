<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# eltwise_layer: context

## What it is

Element-wise layer. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/eltwise_layer.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 27 modules; the top is `eltwise_layer`. License: `MIT`.

## Interface

Clock: `clk`, `clk_mem`.
Reset: `resetn`, `pe_resetn`.
Inputs: `PADDR`, `PWRITE`, `PSEL`, `PENABLE`, `PWDATA`, `scalar_inp`, `mode`, `op`, `bram_select`, `bram_addr_ext` and 2 more.
Outputs: `PRDATA`, `PREADY`, `bram_rdata_ext`.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s eltwise_layer rtl/eltwise_layer.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/eltwise_layer.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
