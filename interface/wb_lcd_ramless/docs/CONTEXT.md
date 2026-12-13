<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# wb_lcd_ramless: context

## What it is

Wishbone-controlled character LCD driver without the RAM for the display text. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `LGPL-3.0-or-later`. The top module is `wb_lcd`, among 3 RTL files.

## Interface

Clock: `wb_clk_i`.
Reset: `wb_rst_i`.
Inputs: `wb_dat_i`, `wb_adr_i`, `wb_sel_i`, `wb_we_i`, `wb_cyc_i`, `wb_stb_i`.
Outputs: `wb_dat_o`, `wb_ack_o`, `SF_D`, `LCD_E`, `LCD_RS`, `LCD_RW`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s wb_lcd -I rtl rtl/delay_counter.v rtl/lcd_display.v rtl/wb_lcd.v
```
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/wb_lcd_ramless.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
