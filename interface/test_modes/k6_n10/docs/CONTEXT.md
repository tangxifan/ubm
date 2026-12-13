<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# k6_n10: context

## What it is

Test design for the operating modes of a K6 N10 architecture: adder and shift register modes. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `MIT`. The top module is `test_modes`, among 1 RTL file.

## Interface

Clock: `clk`.
Inputs: `a_0`, `a_1`, `a_2`, `a_3`, `b_0`, `b_1`, `b_2`, `b_3`, `cin`, `e`, `f`, `g`.
Outputs: `sum_0`, `sum_1`, `sum_2`, `sum_3`, `cout`, `x`, `y`, `z`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s test_modes K6N10_test_modes.v
```
There is no testbench in this directory.
`Makefile` and the cocotb test run the cocotb simulation of the ubm repository (`make`, needs cocotb).

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/k6_n10.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
