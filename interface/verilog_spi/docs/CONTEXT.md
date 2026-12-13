<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# verilog_spi: context

## What it is

SPI master and slave (verilog_spi): all four modes, inverted data order, custom word size. From github (https://github.com/janschiefer/verilog_spi), revision `b7ecd170f107e060fb57e267755bde7228b71fe9`. The RTL is copied unchanged; the license is `LGPL-2.1-only`. The top module is `fpga_top`, among 5 RTL files.

## Interface

Clock: `WF_CLK`, `SIGNAL_CLOCK_OUT`, `SIGNAL_CLOCK_IN`.
Inputs: `SIGNAL_SS_IN`, `SIGNAL_DATA_IN`.
Outputs: `SIGNAL_CLOCK_OUT`, `SIGNAL_SS_OUT`, `SIGNAL_DATA_OUT`, `TEST_SIGNAL_OUT`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2012 -t null -s fpga_top rtl/clock_divider.v rtl/neg_edge_det.v rtl/pos_edge_det.v rtl/spi2.v rtl/spi_module.v
```
With the testbench `testbench_spi`:

```
iverilog -g2012 -o tb.vvp -s testbench_spi rtl/clock_divider.v rtl/neg_edge_det.v rtl/pos_edge_det.v rtl/spi2.v rtl/spi_module.v testbench/testbench.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/verilog_spi.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
