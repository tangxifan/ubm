<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# test_mode_low: context

## What it is

Small test design for the operating modes of an architecture. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `MIT`. The top module is `test_mode_low`, among 1 RTL file.

## Interface

Clock: `clk`.
Reset: `reset`.
Inputs: `a`, `b`.
Outputs: `out`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s test_mode_low test_mode_low.v
```
There is no testbench in this directory.
`Makefile` and the cocotb test run the cocotb simulation of the ubm repository (`make`, needs cocotb).

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/test_mode_low.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
