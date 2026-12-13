<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# chacha: context

## What it is

ChaCha stream cipher core (8, 12 and 20 rounds, 128/256-bit keys) with a 32-bit memory-mapped register interface (Secworks). Copied unchanged from src/rtl/ of https://github.com/secworks/chacha at revision `d4626d1b21a0b7676f4f9d9f06cc04c210511b7c`; license `BSD-2-Clause`. The 3 RTL files hold 3 modules; the top is `chacha`.

## Interface

Clock: `clk`. Reset: `reset_n`, active low, asynchronous. The core is driven through a register map (`cs`, `we`, the address, `write_data`, `read_data`); the register addresses are in the header of `rtl/chacha.v`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s chacha rtl/chacha_qr.v rtl/chacha_core.v rtl/chacha.v
```

There is no testbench in this directory. The upstream testbenches are in src/tb/ of the upstream repository.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- `constraints/chacha.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption.
