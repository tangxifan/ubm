<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# proxy_3: context

## What it is

Synthetic proxy benchmark 3, made by the koios_proxy_benchmarks generator. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios_proxy/proxy.3.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 152 modules; the top is `top`. License: `MIT`.

## Interface

Clock: `clk`.
Reset: `reset`.
Inputs: `top_inp`.
Outputs: `top_outp`.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s top rtl/proxy.3.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/proxy_3.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
