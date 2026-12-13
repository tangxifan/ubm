<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# k4_n4: context

## What it is

Test design for the operating modes of a K4 N4 architecture. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `MIT`. The top module is `K4n4_test`, among 1 RTL file.

## Interface

Clock: `clk`.
Inputs: `a`, `b`, `c`.
Outputs: `XOR`, `XNOR`, `AND`, `NAND`, `OR`, `NOR`, `XOR_sync`, `XNOR_sync`, `AND_sync`, `NAND_sync`, `OR_sync`, `NOR_sync`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s K4n4_test K4N4_test_modes.v
```
There is no testbench in this directory.
`Makefile` and the cocotb test run the cocotb simulation of the ubm repository (`make`, needs cocotb).

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/k4_n4.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
