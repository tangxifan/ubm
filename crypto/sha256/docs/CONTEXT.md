<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# sha256: context

## What it is

SHA-256 hash core with a 32-bit memory-mapped register interface (Secworks). Copied unchanged from src/rtl/ of https://github.com/secworks/sha256 at revision `ccb3c08a2e268dfffd14d0a9f3fc55bf36de2b48`; license `BSD-2-Clause`. The 6 RTL files hold 6 modules; the top is `sha256`.

## Interface

Clock: `clk`. Reset: `reset_n`, active low, asynchronous. The core is driven through a register map (`cs`, `we`, `address`, `write_data`, `read_data`); the register addresses are in the header comments of `rtl/sha256.v`.

- `clk` (in)
- `reset_n` (in)
- `cs` (in)
- `we` (in)
- `address` (in, 8 bits)
- `write_data` (in, 32 bits)
- `read_data` (out, 32 bits)
- `error` (out)

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s sha256 rtl/sha256_k_constants.v rtl/sha256_w_mem.v rtl/sha256_core.v rtl/sha256_final_padding.v rtl/sha256_core_with_final_padding.v rtl/sha256.v
```

There is no testbench in this directory. The upstream testbenches are in src/tb/ of the upstream repository; known-answer vectors for SHA-256 are in NIST CAVP.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- `constraints/sha256.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
