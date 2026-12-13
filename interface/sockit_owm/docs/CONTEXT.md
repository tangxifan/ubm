<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# sockit_owm: context

## What it is

1-Wire (Dallas/Maxim) master with a bus interface. From github (https://github.com/jeras/sockit_owm). The RTL is copied unchanged; the license is `LGPL-3.0-or-later`. The top module is `sockit_owm`, among 2 RTL files.

## Interface

Clock: `clk`.
Reset: `rst`.
Inputs: `bus_ren`, `bus_wen`, `bus_adr`, `bus_wdt`, `owr_i`.
Outputs: `bus_rdt`, `bus_irq`, `owr_p`, `owr_e`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s sockit_owm rtl/sockit_owm.v rtl/wishbone2bus.v
```
With the testbench `onewire_tb`:

```
iverilog -g2005 -o tb.vvp -s onewire_tb rtl/sockit_owm.v rtl/wishbone2bus.v testbench/onewire_slave_model.v testbench/onewire_tb.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/sockit_owm.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
