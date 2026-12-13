<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# sha: context

## What it is

SHA-1 hash core. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/sha.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 1 module; the top is `sha1`. License: `LicenseRef-opencores-unrestricted`.

## Interface

Clock: `clk_i`.
Reset: `rst_i`.
Inputs: `text_i`, `cmd_i`, `cmd_w_i`.
Outputs: `text_o`, `cmd_o`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s sha1 rtl/sha.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/sha.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
