<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# opencores_can: context

## What it is

WISHBONE-compatible CAN bus controller (OpenCores can). From opencores (https://opencores.org/projects/can). The RTL is copied unchanged; the license is `LGPL-2.1-or-later`. The top module is `can_top`, among 12 RTL files.

## Interface

Clock: `wb_clk_i`, `clk_i`, `clkout_o`.
Reset: `wb_rst_i`, `rst_i`.
Inputs: `wb_dat_i`, `wb_cyc_i`, `wb_stb_i`, `wb_we_i`, `wb_adr_i`, `ale_i`, `rd_i`, `wr_i`, `cs_can_i`, `rx_i`, `mbist_si_i`, `mbist_ctrl_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `tx_o`, `bus_off_on`, `irq_on`, `clkout_o`, `mbist_so_o`.
Inouts: `port_0_io`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s can_top -I rtl/verilog -I testbench rtl/verilog/can_acf.v rtl/verilog/can_bsp.v rtl/verilog/can_btl.v rtl/verilog/can_crc.v rtl/verilog/can_fifo.v rtl/verilog/can_ibo.v rtl/verilog/can_register.v rtl/verilog/can_register_asyn.v rtl/verilog/can_register_asyn_syn.v rtl/verilog/can_register_syn.v rtl/verilog/can_registers.v rtl/verilog/can_top.v
```
With the testbench `can_testbench`:

```
iverilog -g2005 -o tb.vvp -s can_testbench -I rtl/verilog -I testbench rtl/verilog/can_acf.v rtl/verilog/can_bsp.v rtl/verilog/can_btl.v rtl/verilog/can_crc.v rtl/verilog/can_fifo.v rtl/verilog/can_ibo.v rtl/verilog/can_register.v rtl/verilog/can_register_asyn.v rtl/verilog/can_register_asyn_syn.v rtl/verilog/can_register_syn.v rtl/verilog/can_registers.v rtl/verilog/can_top.v testbench/can_testbench.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/opencores_can.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
