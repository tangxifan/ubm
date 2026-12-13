<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# picosoc: context

## What it is

PicoSoC, a small RISC-V system on chip around PicoRV32: a UART, a memory-mapped SPI flash controller and an on-chip RAM. Copied unchanged from picosoc/ and picorv32.v of https://github.com/YosysHQ/picorv32 at revision `ef203c2b0a3fb793280f5114941416c425c5b461`; license `ISC`. The 4 RTL files hold 14 modules; the top is `picosoc`.

## Interface

Clock: `clk`, `flash_clk`.
Reset: `resetn`.
Inputs: `iomem_ready`, `iomem_rdata`, `irq_5`, `irq_6`, `irq_7`, `ser_rx`, `flash_io0_di`, `flash_io1_di`, `flash_io2_di`, `flash_io3_di`.
Outputs: `iomem_valid`, `iomem_wstrb`, `iomem_addr`, `iomem_wdata`, `ser_tx`, `flash_csb`, `flash_clk`, `flash_io0_oe`, `flash_io1_oe`, `flash_io2_oe` and 5 more.
The full list, with widths (those that a text scan could evaluate), is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s picosoc rtl/picosoc.v rtl/simpleuart.v rtl/spimemio.v rtl/picorv32.v
```

There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The program runs from an SPI flash, so the design has no memory initialization file and no testbench here; the upstream testbenches need a firmware image built with a RISC-V toolchain.
- `constraints/picosoc.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
