<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# or1200: context

## What it is

OpenRISC 1200 processor core. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/or1200.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 16 modules; the top is `or1200_flat`. License: `LGPL-2.1-or-later`.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `icpu_dat_i`, `icpu_ack_i`, `icpu_rty_i`, `icpu_err_i`, `icpu_adr_i`, `icpu_tag_i`, `du_stall`, `du_addr`, `du_dat_du`, `du_read` and 16 more.
Outputs: `ic_en`, `icpu_adr_o`, `icpu_cycstb_o`, `icpu_sel_o`, `icpu_tag_o`, `immu_en`, `ex_insn`, `ex_freeze`, `id_pc`, `branch_op` and 17 more.
The full list, with widths, is in `design.json`.

## How to verify

The RTL did not compile with Icarus Verilog when this directory was made; the VTR flow reads it with Odin II.

There is no testbench in this directory.

The RTL instantiates dual_port_ram, the memory primitives of the VTR benchmarks. The file does not define them (Odin II infers them as memories), so Icarus Verilog stops at them and another tool needs a model of them.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/or1200.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
