<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# aes: context

## What it is

AES block cipher core, 128/256-bit keys, iterative, encrypt and decrypt, with a 32-bit memory-mapped register interface (Secworks). Copied unchanged from src/rtl/ of https://github.com/secworks/aes at revision `422caf0c7099b00fff748d903e5494812d4a1dde`; license `BSD-2-Clause`. The 7 RTL files hold 7 modules; the top is `aes`.

## Interface

Clock: `clk`. Reset: `reset_n`, active low, asynchronous. The core is driven through a register map (`cs`, `we`, `address`, `write_data`, `read_data`); the register addresses are in the header comments of `rtl/aes.v`.

- `clk` (in)
- `reset_n` (in)
- `cs` (in)
- `we` (in)
- `address` (in, 8 bits)
- `write_data` (in, 32 bits)
- `read_data` (out, 32 bits)

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s aes rtl/aes_sbox.v rtl/aes_inv_sbox.v rtl/aes_key_mem.v rtl/aes_encipher_block.v rtl/aes_decipher_block.v rtl/aes_core.v rtl/aes.v
```

There is no testbench in this directory. The upstream testbenches are in src/tb/ of the upstream repository; known-answer vectors for AES are in NIST CAVP.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- `constraints/aes.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
