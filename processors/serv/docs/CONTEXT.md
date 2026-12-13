<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# serv: context

## What it is

SERV, the SErial RISC-V CPU: a bit-serial RV32I core, among the smallest RISC-V cores. Copied unchanged from rtl/ of https://github.com/olofk/serv at revision `f200eb2ed7b69ac1c6b8eddd47654522aeee5ce8`; license `ISC`. The 18 RTL files hold 18 modules; the top is `serv_top`.

## Interface

Clock: `clk`.
Reset: `i_rst`.
Inputs: `i_timer_irq`, `i_rf_ready`, `i_rdata0`, `i_rdata1`, `i_ibus_rdt`, `i_ibus_ack`, `i_dbus_rdt`, `i_dbus_ack`, `i_ext_ready`, `i_ext_rd`.
Outputs: `rvfi_valid`, `rvfi_order`, `rvfi_insn`, `rvfi_trap`, `rvfi_halt`, `rvfi_intr`, `rvfi_mode`, `rvfi_ixl`, `rvfi_rs1_addr`, `rvfi_rs2_addr` and 32 more.
The full list, with widths (those that a text scan could evaluate), is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s serv_top rtl/serv_aligner.v rtl/serv_alu.v rtl/serv_bufreg.v rtl/serv_bufreg2.v rtl/serv_compdec.v rtl/serv_csr.v rtl/serv_ctrl.v rtl/serv_debug.v rtl/serv_decode.v rtl/serv_immdec.v rtl/serv_mem_if.v rtl/serv_rf_if.v rtl/serv_rf_ram.v rtl/serv_rf_ram_if.v rtl/serv_rf_top.v rtl/serv_state.v rtl/serv_synth_wrapper.v rtl/serv_top.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The register file is the module serv_rf_ram, a memory that the user of the core provides or that a tool infers.
- The upstream servant SoC and its testbench are not here: they would need more than 20 rtl files (R-26 of the design-directory spec).
- `constraints/serv.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
