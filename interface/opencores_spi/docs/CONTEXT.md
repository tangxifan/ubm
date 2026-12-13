<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# opencores_spi: context

## What it is

SPI master and slave pair with a testbench that connects them (OpenCores spi). From opencores (https://opencores.org/projects/spi). The RTL is copied unchanged; the license is `LGPL-2.1-or-later`. The top module is `spi_master`, among 2 RTL files.

## Interface

Clock: `clk`.
Reset: `rstb`.
Inputs: `mlb`, `start`, `tdat`, `cdiv`, `din`.
Outputs: `ss`, `sck`, `dout`, `done`, `rdata`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s spi_master rtl/spi_master.v rtl/spi_slave.v
```
With the testbench `TB_SPI_MasSlv`:

```
iverilog -g2005 -o tb.vvp -s TB_SPI_MasSlv rtl/spi_master.v rtl/spi_slave.v testbench/TB_SPI_MasSlv.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- The file set also has spi_slave; the top is the master, and the testbench connects both.
- `constraints/opencores_spi.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
