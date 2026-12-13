<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# clstm_like_medium: context

## What it is

C-LSTM-like accelerator (block-circulant LSTM), medium configuration. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/clstm_like.medium.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 81 modules; the top is `C_LSTM_datapath`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `reset`.
Inputs: `wdata_stage1`, `wen_stage1`, `wdata_stage2`, `wen_stage2`, `wdata_stage3`, `wen_stage3`, `i_X_data_0`, `i_X_data_1`, `i_X_data_2`, `i_X_data_3` and 15 more.
Outputs: `o_valid`, `o_Yt_0_0`, `o_Yt_0_1`, `o_Yt_0_2`, `o_Yt_0_3`, `o_Yt_0_4`, `o_Yt_0_5`, `o_Yt_0_6`, `o_Yt_0_7`, `o_Yt_0_8` and 24 more.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s C_LSTM_datapath rtl/clstm_like.medium.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/clstm_like_medium.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
