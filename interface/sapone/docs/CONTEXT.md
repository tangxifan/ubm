<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# sapone: context

## What it is

SAP-1 simple-as-possible 8-bit computer. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `MIT`. The top module is `SAPone`, among 10 RTL files.

## Interface

Clock: `clk`.
Reset: `clr_`.
Outputs: `SAP_out`, `con`, `bus`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s SAPone rtl/ACC.v rtl/ADDSUB.v rtl/BRegister.v rtl/Controller.v rtl/IR.v rtl/MAR.v rtl/OutputRegister.v rtl/PC.v rtl/ROM.v rtl/SAPone.v
```
With the testbench `testSAPone`:

```
iverilog -g2005 -o tb.vvp -s testSAPone rtl/ACC.v rtl/ADDSUB.v rtl/BRegister.v rtl/Controller.v rtl/IR.v rtl/MAR.v rtl/OutputRegister.v rtl/PC.v rtl/ROM.v rtl/SAPone.v testbench/testSAPone.v
```

The testbench is not self-checking unless its own text says so; read it before you rely on a pass.
`Makefile` and the cocotb test run the cocotb simulation of the ubm repository (`make`, needs cocotb).

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/sapone.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
