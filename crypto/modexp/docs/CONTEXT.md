<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# modexp: context

## What it is

Modular exponentiation core (Montgomery multiplication, up to 8192-bit operands) with a 32-bit memory-mapped register interface (Secworks). Copied unchanged from src/rtl/ of https://github.com/secworks/modexp at revision `7a3211e0008c7b77c295640079bf014bc57ac6d6`; license `BSD-2-Clause`. The 11 RTL files hold 11 modules; the top is `modexp`.

## Interface

Clock: `clk`. Reset: `reset_n`, active low, asynchronous. The core is driven through a register map (`cs`, `we`, the address, `write_data`, `read_data`); the register addresses are in the header of `rtl/modexp.v`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s modexp rtl/adder32.v rtl/shl32.v rtl/shr32.v rtl/blockmem1r1w.v rtl/blockmem2r1w.v rtl/blockmem2r1wptr.v rtl/blockmem2rptr1w.v rtl/montprod.v rtl/residue.v rtl/modexp_core.v rtl/modexp.v
```

There is no testbench in this directory. The upstream testbenches are in src/tb/ of the upstream repository.

## Notes for changes

- Do not edit the copied files: their source is the upstream repository.
- The upstream files blockmem_rw32_r64.v, blockmem_rw32_r128.v and blockmem_rw32_r256.v are not copied: modexp does not instantiate them, and the last one declares the module name blockmem_rw32_r128 a second time.
- `constraints/modexp.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption.
