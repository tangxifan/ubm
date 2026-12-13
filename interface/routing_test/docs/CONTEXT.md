<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# routing_test: context

## What it is

Three registered inputs routed to three outputs, a small design for testing the routing of a device. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `MIT`. The top module is `routing_test`, among 1 RTL file.

## Interface

Clock: `clk`.
Inputs: `IN0`, `IN1`, `IN2`.
Outputs: `OUT0`, `OUT1`, `OUT2`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s routing_test routing_test.v
```
There is no testbench in this directory.
`Makefile` and the cocotb test run the cocotb simulation of the ubm repository (`make`, needs cocotb).

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/routing_test.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
