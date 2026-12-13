<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# bwave_like_fixed_large: context

## What it is

Brainwave-like neural processing unit, fixed-point, large configuration. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/bwave_like.fixed.large.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 20 modules; the top is `NPU`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `reset_npu`.
Outputs: `output_data_DRAM`, `dram_addr`, `dram_write_enable`, `get_instr`.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s NPU rtl/bwave_like.fixed.large.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/bwave_like_fixed_large.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
