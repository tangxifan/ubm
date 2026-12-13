<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# present: context

## What it is

PRESENT-80 lightweight block cipher, iterative, one round per clock, on-the-fly key schedule. Encryption only. Written in-house (not an upstream copy); one RTL file with the module `present80`.

## Interface

Clock: `clk`. Reset: `rst_n`, active low, asynchronous.
Inputs: `start` (one-cycle pulse that loads `key` and `pt`), `key` (80 bits), `pt` (64 bits).
Outputs: `ct` (64 bits), `done` (high after 32 cycles, until the next `start`).

## How to verify

`tb/present80_tb.v` is a self-checking testbench with the known-answer vectors of the PRESENT paper (Bogdanov et al., 2007), appendix 1. It prints `PASS` when all match:

```
iverilog -g2005 -o sim.vvp -s present80_tb rtl/present80.v tb/present80_tb.v && vvp sim.vvp
```

Write `sim.vvp` outside the design directory (R-15).

## Notes for changes

- `constraints/present.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption.
- Only encryption is implemented; there is no decryption path.
