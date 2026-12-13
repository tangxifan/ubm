<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# risc_posedge_clk: context

## What it is

An 8-bit RISC processor with its program memory. The top module `RISC_core_mem_top` joins the core
`RISC_core_top` and the memory `Memory`; the core drives an 8-bit address and reads an 8-bit word.
The testbench `RISC_testbench` also instantiates `RISC_core_mem_top`.

## Architecture

- **Datapath.** `ALU` (add, subtract, AND, NOT), `PC` (8-bit program counter with load and
  increment), `IR` (instruction register), four 8-bit registers `Reg_8bit` (R0 to R3), one
  `Reg_1bit` (zero flag), and the multiplexers `Mux_31` and `Mux_51` that form the 8-bit bus.
- **Controller.** `Controller` is a multi-state FSM that fetches and decodes an instruction (the
  instruction is `opcode_src_dest`, 4 + 2 + 2 bits) and drives the loads and selects.
- **Memory.** `Memory` is `reg [7:0] mem[255:0]` filled by a `case` on the address in an
  `always @(Address)` block: the program and its data are in the RTL. It has no write port and no
  initialization file.
- **Reset and clock.** `clk` rising edge, `rst` synchronous and active high.

## Interface

Inputs: `clk`, `rst`. Outputs: `bus_1_out`, `Reg_R0_out`, `Reg_R1_out`, `Reg_R2_out`,
`Reg_R3_out`, each 8 bits.

## Resources

The ubm datasheet estimates about 150 4-input LUTs and 64 flip-flops, with the 256x8 memory as a
block RAM or distributed memory. No multiplier.

## How to verify

`testbench/RISC_testbench.v` holds `rst` high for 30 ns, then runs the clock (40 ns period) for
6000 ns and stops with `$stop`; it checks no value. The cocotb test `test_risc_posedge_clk.py` does
the same. In this directory:

```
make            # cocotb with icarus (needs cocotb)
iverilog -g2005 -o tb.vvp rtl/*.v testbench/RISC_testbench.v && vvp -n tb.vvp
```

## Notes for changes

- `Makefile` lists the RTL files by name; update it when a file is added.
- `constraints/risc_posedge_clk.sdc` asks for 25 MHz (40 ns), the period of the testbench clock.
