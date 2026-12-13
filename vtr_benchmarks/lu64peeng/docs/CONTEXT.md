<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# lu64peeng: context

## What it is

LU matrix decomposition engine with 64 processing elements. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/LU64PEEng.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 29 modules; the top is `LU64PEEng`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `clk`.
Reset: `burst_begin`, `reset_n`.
Inputs: `start`, `mem_local_rdata`, `mem_local_rdata_valid`, `mem_local_ready`, `mem_local_wdata_req`.
Outputs: `done`, `burst_begin`, `mem_local_be`, `mem_local_read_req`, `mem_local_size`, `mem_local_wdata`, `mem_local_write_req`, `mem_local_addr`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL did not compile with Icarus Verilog when this directory was made; the VTR flow reads it with Odin II.

There is no testbench in this directory.

The RTL instantiates dual_port_ram, the memory primitives of the VTR benchmarks. The file does not define them (Odin II infers them as memories), so Icarus Verilog stops at them and another tool needs a model of them.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/lu64peeng.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
