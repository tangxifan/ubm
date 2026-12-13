<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# wbspi_master: context

## What it is

SPI master core with a Wishbone bus interface. From github (https://github.com/daringpatil3134/SPI_Serial_Peripheral_Interface_Verilog_Modules), revision `0da4e865fb717d6221977ba285118f9a97c6158b`. The RTL is copied unchanged; the license is `CC-BY-NC-SA-4.0`. The top module is `spi_top`, among 5 RTL files.

## Interface

Clock: `wb_clk_in`, `sclk_out`.
Reset: `wb_rst_in`.
Inputs: `wb_adr_in`, `wb_sel_in`, `wb_we_in`, `wb_stb_in`, `wb_cyc_in`, `wb_dat_in`, `miso`.
Outputs: `wb_dat_o`, `wb_ack_out`, `wb_int_o`, `ss_pad_o`, `sclk_out`, `mosi`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s spi_top -I rtl rtl/spi_clgen.v rtl/spi_shift_reg.v rtl/spi_slave.v rtl/spi_top.v rtl/wishbone_master.v
```
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- The license (Creative Commons, non-commercial) restricts commercial use.
- `constraints/wbspi_master.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
