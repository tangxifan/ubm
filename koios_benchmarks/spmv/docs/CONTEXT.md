<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# spmv: context

## What it is

Sparse matrix-vector multiplication. One of the Koios deep-learning benchmarks (https://github.com/verilog-to-routing/vtr-verilog-to-routing, `vtr_flow/benchmarks/verilog/koios/spmv.v`, revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`), copied unchanged; Koios says it has the license of VTR. The file has 10 modules; the top is `spmv`. License: `MIT AND LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `mat_val_din`, `col_id_din`, `row_id_din`, `mat_val_wren`, `col_id_wren`, `row_id_wren`, `mat_val_addr_ext`, `col_id_addr_ext`, `row_id_addr_ext`, `vector_din` and 2 more.
Outputs: `dout`, `done_reg`.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s spmv -I rtl rtl/spmv.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- rtl/timescale.v is not in the upstream copy: the RTL includes timescale.v and the VTR repository does not hold it. It was added with the OpenCores convention 1ns / 10ps.
- The RTL has the macros complex_dsp and hard_mem (VTR's flow defines them with an include file): when defined, it instantiates architecture-specific hard DSP and memory blocks; as copied here, neither is defined and the design is plain RTL.
- `constraints/spmv.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
