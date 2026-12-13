<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# ch_intrinsics: context

## What it is

Memory initialization sequence (memset) of a hardware-synthesis test suite. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/ch_intrinsics.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 2 modules; the top is `memset`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `clk`.
Reset: `reset`.
Inputs: `start`, `m`, `c`, `n`.
Outputs: `finish`, `memory_controller_write_enable`, `memory_controller_address`, `memory_controller_in`, `memory_controller_out`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL did not compile with Icarus Verilog when this directory was made; the VTR flow reads it with Odin II.

There is no testbench in this directory.

The RTL instantiates single_port_ram, the memory primitives of the VTR benchmarks. The file does not define them (Odin II infers them as memories), so Icarus Verilog stops at them and another tool needs a model of them.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/ch_intrinsics.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
