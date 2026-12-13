<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# risc_posedge_clk

8-bit RISC core: an ALU (add, subtract, AND, NOT), a multi-state controller, a program counter, an
instruction register, four general-purpose registers (R0 to R3) and a 256x8 memory that holds the
program. All registers use the rising edge of `clk` and a synchronous, active-high `rst`.

From the micro benchmark suite ubm (https://github.com/tangxifan/ubm), under the MIT licence. The
timing constraints and the documentation were written for Weft under the Apache License 2.0.

| Path | What it is |
|---|---|
| `rtl/*.v` | the RTL, 11 files; the top module is `RISC_core_mem_top` |
| `testbench/RISC_testbench.v` | Verilog testbench: reset, then 6000 ns of clock |
| `test_risc_posedge_clk.py`, `Makefile` | the cocotb version of the testbench, run by `make` here and by the ubm Makefile |
| `constraints/risc_posedge_clk.sdc` | timing constraints: one clock |
| `docs/CONTEXT.md` | the architecture, the interface and how to verify the design |
| `design.json` | the manifest (see `openspec/specs/design-directory/spec.md`) |
| `CHECKSUMS.sha256` | the SHA-256 of every file |

Top module: `RISC_core_mem_top`. It needs 4-input LUTs and flip-flops with a synchronous reset; the
256x8 memory is a case statement and comes out as logic or as a memory, as the tool decides.
