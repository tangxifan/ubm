<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# opencores_uart16550: context

## What it is

WISHBONE-compatible 16550-style UART (OpenCores uart16550). From opencores (https://opencores.org/projects/uart16550). The RTL is copied unchanged; the license is `LGPL-2.1-or-later`. The top module is `uart_top`, among 10 RTL files.

## Interface

Clock: `wb_clk_i`.
Reset: `wb_rst_i`.
Inputs: `wb_adr_i`, `wb_dat_i`, `wb_we_i`, `wb_stb_i`, `wb_cyc_i`, `wb_sel_i`, `srx_pad_i`, `cts_pad_i`, `dsr_pad_i`, `ri_pad_i`, `dcd_pad_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `int_o`, `stx_pad_o`, `rts_pad_o`, `dtr_pad_o`, `baud_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s uart_top -I rtl -I testbench rtl/raminfr.v rtl/uart_debug_if.v rtl/uart_receiver.v rtl/uart_regs.v rtl/uart_rfifo.v rtl/uart_sync_flops.v rtl/uart_tfifo.v rtl/uart_top.v rtl/uart_transmitter.v rtl/uart_wb.v
```
The testbench `testbench` did not compile with Icarus Verilog when this directory was made.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/opencores_uart16550.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
