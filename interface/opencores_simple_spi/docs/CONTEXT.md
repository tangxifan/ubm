<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# opencores_simple_spi: context

## What it is

WISHBONE-compatible simple SPI master controller (OpenCores simple_spi). From opencores (https://opencores.org/projects/simple_spi). The RTL is copied unchanged; the license is `LicenseRef-opencores-herveille`. The top module is `simple_spi_top`, among 2 RTL files.

## Interface

Clock: `clk_i`.
Reset: `rst_i`.
Inputs: `cyc_i`, `stb_i`, `adr_i`, `we_i`, `dat_i`, `miso_i`.
Outputs: `dat_o`, `ack_o`, `inta_o`, `sck_o`, `mosi_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s simple_spi_top -I rtl -I testbench rtl/fifo4.v rtl/simple_spi_top.v
```
The testbench `tst_bench_top` did not compile with Icarus Verilog when this directory was made.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/opencores_simple_spi.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
