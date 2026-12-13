<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# opencores_ptc: context

## What it is

WISHBONE-compatible PWM, timer and counter core (OpenCores ptc). From opencores (https://opencores.org/projects/ptc). The RTL is copied unchanged; the license is `LGPL-2.1-or-later`. The top module is `ptc_top`, among 1 RTL file.

## Interface

Clock: `wb_clk_i`.
Reset: `wb_rst_i`.
Inputs: `wb_cyc_i`, `wb_adr_i`, `wb_dat_i`, `wb_sel_i`, `wb_we_i`, `wb_stb_i`, `gate_clk_pad_i`, `capt_pad_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `wb_err_o`, `wb_inta_o`, `pwm_pad_o`, `oen_padoen_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s ptc_top -I rtl -I testbench rtl/ptc_top.v
```
With the testbench `tb_top`:

```
iverilog -g2005 -o tb.vvp -s tb_top -I rtl -I testbench rtl/ptc_top.v testbench/clkrst.v testbench/tb_tasks.v testbench/tb_top.v testbench/wb_master.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/opencores_ptc.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
