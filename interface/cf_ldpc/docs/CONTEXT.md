<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# cf_ldpc: context

## What it is

Low-density parity-check (LDPC) decoder, Gallager's "A" algorithm, hard decision, one iteration per clock cycle. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `BSD-2-Clause`. The top module is `cf_ldpc`, among 1 RTL file.

## Interface

Clock: `clock_c`.
Inputs: `start_i`, `message_i`.
Outputs: `valid_o`, `message_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s cf_ldpc rtl/cf_ldpc.v
```
There is no testbench in this directory.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- The file has 103 modules cf_ldpc_1 to cf_ldpc_103 next to the top; the design is large for its one file.
- `constraints/cf_ldpc.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
