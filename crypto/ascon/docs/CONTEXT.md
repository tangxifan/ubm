<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# ascon: context

## What it is

Ascon permutation (6, 8 or 12 rounds), the core of Ascon-AEAD and Ascon-Hash, one round per clock. Written in-house; one RTL file with the module `ascon_p`. Only the permutation is here: the IV, absorbing, squeezing and the AEAD phases belong to the user of the core.

## Interface

Clock: `clk`. Reset: `rst_n`, active low, asynchronous.
Inputs: `start` (one-cycle pulse that loads `state_in`), `rounds` (6, 8 or 12), `state_in` (320 bits: x0 at `[319:256]` down to x4 at `[63:0]`).
Outputs: `state_out` (320 bits), `done` (high after `rounds` cycles, until the next `start`).

## How to verify

`tb/ascon_p_tb.v` is a self-checking testbench: it computes the Ascon-Hash (Ascon v1.2) digest of the empty message with the core and compares it with the published value. It prints `PASS` when it matches:

```
iverilog -g2005 -o sim.vvp -s ascon_p_tb rtl/ascon_p.v tb/ascon_p_tb.v && vvp sim.vvp
```

Write `sim.vvp` outside the design directory (R-15).

## Notes for changes

- The test exercises p12 only. The 6- and 8-round settings are not covered.
- The expected digest was written from memory of the Ascon-Hash known-answer file; a match of all 256 bits is strong evidence, but it is not a copy of an official file in this repository.
- `constraints/ascon.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption.
