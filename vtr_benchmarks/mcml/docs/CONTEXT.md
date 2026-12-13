<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# mcml: context

## What it is

Monte Carlo simulation of light transport in multi-layered tissue. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/mcml.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 36 modules; the top is `mcml`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `clk`.
Reset: `reset`.
Inputs: `constants`, `read_constants`, `inc_result`.
Outputs: `result`, `calc_in_progress`, `c_absorb_read_counter`, `c_absorb_write_counter`, `absorb_rdaddress_mux`, `absorb_wraddress_mux`, `absorb_data_mux`, `absorb_wren_mux`, `r_counter`, `c_counter` and 5 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL did not compile with Icarus Verilog when this directory was made; the VTR flow reads it with Odin II.

There is no testbench in this directory.

The RTL instantiates dual_port_ram and single_port_ram, the memory primitives of the VTR benchmarks. The file does not define them (Odin II infers them as memories), so Icarus Verilog stops at them and another tool needs a model of them.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/mcml.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
