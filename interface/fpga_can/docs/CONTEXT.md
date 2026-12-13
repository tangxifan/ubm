<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# fpga_can: context

## What it is

CAN bus controller (FPGA-CAN). From github (https://github.com/WangXuan95/FPGA-CAN), revision `5fe9d439215f4c488aae8e378a8e5287857dc0fc`. The RTL is copied unchanged; the license is `GPL-3.0-only`. The top module is `can_top`, among 3 RTL files.

## Interface

Clock: `clk`.
Reset: `rstn`.
Inputs: `can_rx`, `tx_valid`, `tx_data`.
Outputs: `can_tx`, `tx_ready`, `rx_valid`, `rx_last`, `rx_data`, `rx_id`, `rx_ide`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s can_top rtl/can_level_bit.v rtl/can_level_packet.v rtl/can_top.v
```
With the testbench `tb_can_top`:

```
iverilog -g2005 -o tb.vvp -s tb_can_top rtl/can_level_bit.v rtl/can_level_packet.v rtl/can_top.v testbench/tb_can_top.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/fpga_can.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
