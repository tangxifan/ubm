<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# speck: context

## What it is

Speck128/128 block cipher, iterative, one round per clock, on-the-fly key schedule. Encryption only. Written in-house (not an upstream copy); one RTL file with the module `speck128_128`.

## Interface

Clock: `clk`. Reset: `rst_n`, active low, asynchronous.
Inputs: `start` (one-cycle pulse that loads `key` and `pt`), `key` (128 bits), `pt` (128 bits).
Outputs: `ct` (128 bits), `done` (high after 32 cycles, until the next `start`).

## How to verify

`tb/speck128_128_tb.v` is a self-checking testbench with the known-answer vectors of the Speck paper (Beaulieu et al., 2013), appendix C. It prints `PASS` when all match:

```
iverilog -g2005 -o sim.vvp -s speck128_128_tb rtl/speck128_128.v tb/speck128_128_tb.v && vvp sim.vvp
```

Write `sim.vvp` outside the design directory (R-15).

## Notes for changes

- `constraints/speck.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption.
- Only encryption is implemented; there is no decryption path.
