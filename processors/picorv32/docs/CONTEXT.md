<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# picorv32: context

## What it is

PicoRV32, a small RISC-V (RV32IMC) processor core with optional PCPI multiplier and divider, IRQs and AXI4-Lite, Wishbone and native memory interfaces. Copied unchanged from picorv32.v and testbench_ez.v of https://github.com/YosysHQ/picorv32 at revision `ef203c2b0a3fb793280f5114941416c425c5b461`; license `ISC`. The 1 RTL file hold 8 modules; the top is `picorv32`.

## Interface

Clock: `clk`.
Reset: `resetn`.
Inputs: `mem_ready`, `mem_rdata`, `pcpi_wr`, `pcpi_rd`, `pcpi_wait`, `pcpi_ready`, `irq`.
Outputs: `trap`, `mem_valid`, `mem_instr`, `mem_addr`, `mem_wdata`, `mem_wstrb`, `mem_la_read`, `mem_la_write`, `mem_la_addr`, `mem_la_wdata` and 37 more.
The full list, with widths (those that a text scan could evaluate), is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s picorv32 rtl/picorv32.v
```

With the testbench `testbench`:

```
iverilog -g2005 -o tb.vvp -s testbench rtl/picorv32.v tb/testbench_ez.v
vvp -n tb.vvp
```

Read the testbench before you rely on a pass: it is not known to check results.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- picorv32.v also has the wrappers picorv32_axi and picorv32_wb and the PCPI units; the top is the bare core picorv32, which has parameters for every option.
- testbench_ez.v is the author's self-contained testbench with its program in the file; it is not self-checking beyond what its own text says.
- `constraints/picorv32.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
