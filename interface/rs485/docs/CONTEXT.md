<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# rs485: context

## What it is

RS-485 interface with HDLC framing: receives a serial byte stream at 9600 baud, inserts and removes zero bits, checks the CRC, and sends HDLC frames. From github (https://github.com/baseli/RS-485). The RTL is copied unchanged; the license is `LicenseRef-rs485-unspecified`. The top module is `rs_top`, among 12 RTL files.

## Interface

Clock: `clk50`.
Reset: `rst`.
Inputs: `rx`.
Outputs: `tx`, `data_error`, `crc_error`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s rs_top rtl/clkdiv.v rtl/clkdiv_9600.v rtl/crccheck.v rtl/deletezero.v rtl/hdlc_recivedata.v rtl/hdlc_senddata.v rtl/insertzero.v rtl/rs_top.v rtl/rsrx.v rtl/rstx.v rtl/rx.v rtl/tx.v
```
With the testbench `rs_top_tb`:

```
iverilog -g2005 -o tb.vvp -s rs_top_tb rtl/clkdiv.v rtl/clkdiv_9600.v rtl/crccheck.v rtl/deletezero.v rtl/hdlc_recivedata.v rtl/hdlc_senddata.v rtl/insertzero.v rtl/rs_top.v rtl/rsrx.v rtl/rstx.v rtl/rx.v rtl/tx.v testbench/rs_top_tb.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- The source carries no license text; LICENSE records that.
- `constraints/rs485.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
