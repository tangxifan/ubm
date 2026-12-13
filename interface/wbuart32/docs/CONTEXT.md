<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# wbuart32: context

## What it is

Wishbone-controlled UART with a FIFO (ZipCPU wbuart32). From github (https://github.com/ZipCPU/wbuart32). The RTL is copied unchanged; the license is `GPL-3.0-or-later`. The top module is `wbuart`, among 9 RTL files.

## Interface

Clock: `i_clk`.
Reset: `i_reset`.
Inputs: `i_wb_cyc`, `i_wb_stb`, `i_wb_we`, `i_wb_addr`, `i_wb_data`, `i_wb_sel`, `i_uart_rx`, `i_cts_n`.
Outputs: `o_wb_stall`, `o_wb_ack`, `o_wb_data`, `o_uart_tx`, `o_rts_n`, `o_uart_rx_int`, `o_uart_tx_int`, `o_uart_rxfifo_int`, `o_uart_txfifo_int`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL was not compiled with Icarus Verilog when this directory was made (it did not compile, or needs files that this directory does not hold).
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- rtl/wbuart-insert.v is a fragment that needs the macros of a bus map (UART_SETUP_ADDR and others); it does not compile alone, and the top wbuart does not use it.
- `constraints/wbuart32.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
