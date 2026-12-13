<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# boundtop: context

## What it is

Ray-tracing bounding-box computation (the boundtop part of a ray tracer). One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/boundtop.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 13 modules; the top is `paj_boundtop_hierarchy_no_mem`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `tm3_clk_v0`.
Reset: `globalreset`, `pglobalreset`.
Inputs: `wanttriID`, `resultready`, `braddr_ready`, `brdata_ready`, `addr2_ready`, `data2_ready`, `raygroupvalid01`, `raygroupvalid10`, `rgAddrValid`, `input1`.
Outputs: `triIDvalid`, `globalreset`, `want_braddr`, `want_brdata`, `want_addr2`, `want_data2`, `tm3_sram_adsp`, `busy01`, `busy10`, `rgDone` and 1 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL did not compile with Icarus Verilog when this directory was made; the VTR flow reads it with Odin II.

There is no testbench in this directory.

The RTL instantiates single_port_ram, the memory primitives of the VTR benchmarks. The file does not define them (Odin II infers them as memories), so Icarus Verilog stops at them and another tool needs a model of them.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/boundtop.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
