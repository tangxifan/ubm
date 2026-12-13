<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# keccak: context

## What it is

Keccak-f[1600] permutation, the core of SHA-3 and SHAKE, one round per clock. Written in-house; one RTL file with the module `keccak_f1600`.

## Interface

Clock: `clk`. Reset: `rst_n`, active low, asynchronous.
Inputs: `start` (one-cycle pulse that loads `state_in`), `state_in` (1600 bits, 25 lanes of 64 bits, lane `x + 5*y` at `[64*i +: 64]`).
Outputs: `state_out` (1600 bits), `done` (high after 24 cycles, until the next `start`).

## How to verify

`tb/keccak_f1600_tb.v` is a self-checking testbench: the SHA3-256 digests of the empty string and of `abc` (one block each), with expected values computed by Python `hashlib.sha3_256`. It prints `PASS` when both match:

```
iverilog -g2012 -o sim.vvp -s keccak_f1600_tb rtl/keccak_f1600.v tb/keccak_f1600_tb.v && vvp sim.vvp
```

Write `sim.vvp` outside the design directory (R-15). The RTL also compiles with `-g2005`.

## Notes for changes

- Only the permutation is here: padding and the absorb/squeeze control belong to the user of the core.
- `constraints/keccak.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption.
