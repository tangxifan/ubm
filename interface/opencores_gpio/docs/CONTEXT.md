<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# opencores_gpio: context

## What it is

WISHBONE-compatible general-purpose I/O controller (OpenCores gpio). From opencores (https://opencores.org/projects/gpio). The RTL is copied unchanged; the license is `LGPL-2.1-or-later`. The top module is `gpio_top`, among 1 RTL file.

## Interface

Clock: `wb_clk_i`, `clk_pad_i`.
Reset: `wb_rst_i`.
Inputs: `wb_cyc_i`, `wb_adr_i`, `wb_dat_i`, `wb_sel_i`, `wb_we_i`, `wb_stb_i`, `aux_i`, `ext_pad_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `wb_err_o`, `wb_inta_o`, `ext_pad_o`, `ext_padoe_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s gpio_top -I rtl -I testbench rtl/gpio_top.v
```
With the testbench `gpio_testbench`:

```
iverilog -g2005 -o tb.vvp -s gpio_testbench -I rtl -I testbench rtl/gpio_top.v testbench/clkrst.v testbench/gpio_mon.v testbench/gpio_testbench.v testbench/tb_tasks.v testbench/wb_master.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/opencores_gpio.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
