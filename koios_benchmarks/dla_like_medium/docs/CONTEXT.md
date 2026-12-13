<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# dla_like_medium: context

## What it is

Deep-learning-accelerator-like design, medium configuration. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/dla_like.medium.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 102 modules; the top is `DLA`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `i_reset`.
Inputs: `i_ddr_wen_0_0`, `i_ddr_0_0`, `i_ddr_wen_0_1`, `i_ddr_0_1`, `i_ddr_wen_0_2`, `i_ddr_0_2`, `i_ddr_wen_0_3`, `i_ddr_0_3`, `i_ddr_wen_1_0`, `i_ddr_1_0` and 38 more.
Outputs: `o_dummy_out_0_0`, `o_dummy_out_0_1`, `o_dummy_out_0_2`, `o_dummy_out_0_3`, `o_dummy_out_1_0`, `o_dummy_out_1_1`, `o_dummy_out_1_2`, `o_dummy_out_1_3`, `o_dummy_out_2_0`, `o_dummy_out_2_1` and 15 more.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s DLA rtl/dla_like.medium.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/dla_like_medium.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
