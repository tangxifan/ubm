<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# ibex: context

## What it is

Ibex, a small 32-bit RISC-V core (lowRISC), with its register file and the generic primitives of lowRISC prim. Copied unchanged from rtl/, vendor/lowrisc_ip/ and formal/data_ind_timing/ of https://github.com/lowRISC/ibex at revision `741f02acd1a9dddf5d4ce04a7274b97a04b60264`; license `Apache-2.0`. The 28 RTL files hold 28 modules and packages; the top is `ibex_top`.

## Interface

Clock: `clk_i`.
Reset: `rst_ni`, `scan_rst_ni`.
Inputs: `test_en_i`, `hart_id_i`, `boot_addr_i`, `trvk_heap_base_addr_i`, `instr_gnt_i`, `instr_rvalid_i`, `instr_rdata_i`, `instr_rdata_intg_i`, `instr_err_i`, `data_gnt_i` and 18 more.
Outputs: `instr_req_o`, `instr_addr_o`, `data_req_o`, `data_we_o`, `data_be_o`, `data_addr_o`, `data_wdata_o`, `data_wdata_intg_o`, `trvk_revbm_req_o`, `trvk_revbm_addr_o` and 53 more.
The full list, with the widths that a text scan could evaluate, is in `design.json`.

## How to verify

The RTL passes Verilator (lint only):

```
verilator --lint-only -Wno-fatal -sv --top-module ibex_top -Irtl/include -DSYNTHESIS rtl/ibex_cheriot_pkg.sv rtl/ibex_pkg.sv rtl/prim/prim_util_pkg.sv rtl/prim/prim_mubi_pkg.sv rtl/prim/prim_secded_pkg.sv rtl/prim/prim_count_pkg.sv rtl/prim/prim_cipher_pkg.sv rtl/prim/prim_ram_1p_pkg.sv rtl/ibex_alu.sv rtl/ibex_compressed_decoder.sv rtl/ibex_controller.sv rtl/ibex_core.sv rtl/ibex_counter.sv rtl/ibex_cs_registers.sv rtl/ibex_csr.sv rtl/ibex_decoder.sv rtl/ibex_ex_block.sv rtl/ibex_fetch_fifo.sv rtl/ibex_id_stage.sv rtl/ibex_if_stage.sv rtl/ibex_load_store_unit.sv rtl/ibex_multdiv_fast.sv rtl/ibex_prefetch_buffer.sv rtl/ibex_register_file_ff.sv rtl/ibex_top.sv rtl/ibex_wb_stage.sv rtl/prim/prim_buf.sv rtl/prim/prim_clock_gating.sv
```

The files are listed in dependency order: the packages first.

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- Only the files that the default parameters of ibex_top need are copied: fast multiplier and divider, flip-flop register file, no instruction cache, PMP, dummy instructions, lockstep or secure mode.
- Another configuration needs more files of the Ibex repository (ibex_icache, ibex_pmp, ibex_lockstep, ibex_multdiv_slow, the other register files, the prim_secded and prim_ram_1p_scr files).
- rtl/include/formal_tb_frag.svh comes from formal/data_ind_timing of the Ibex repository: ibex_multdiv_fast includes it under `ifdef FORMAL, and the design directory format needs the included file.
- The prim files are the generic implementations (prim_generic); a device may need its own clock gate and flip-flops.
- `constraints/ibex.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
