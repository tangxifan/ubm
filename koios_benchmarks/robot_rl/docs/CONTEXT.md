<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# robot_rl: context

## What it is

Reinforcement-learning robot maze solver. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/robot_rl.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 10 modules; the top is `robot_maze`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `reset`.
Inputs: `mode`.
Outputs: `Q_1`, `Q_2`, `Q_3`, `Q_4`, `Q_5`, `Q_6`, `Q_7`, `Q_8`, `Q_9`, `Q_10` and 2 more.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s robot_maze rtl/robot_rl.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/robot_rl.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
