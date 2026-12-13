<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# gemm_layer: context

## What it is

General matrix multiplication (fully-connected) layer. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/gemm_layer.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 22 modules; the top is `gemm_layer`. License: `MIT`.

## Interface

Clock: `s00_axi_aclk`.
Reset: `s00_axi_aresetn`.
Inputs: `bram_rdata_a`, `bram_rdata_b`, `bram_rdata_c`, `s00_axi_awaddr`, `s00_axi_awprot`, `s00_axi_awvalid`, `s00_axi_wdata`, `s00_axi_wstrb`, `s00_axi_wvalid`, `s00_axi_bready` and 4 more.
Outputs: `bram_addr_a`, `bram_wdata_a`, `bram_we_a`, `bram_en_a`, `bram_addr_b`, `bram_wdata_b`, `bram_we_b`, `bram_en_b`, `bram_addr_c`, `bram_wdata_c` and 10 more.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s gemm_layer rtl/gemm_layer.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/gemm_layer.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
