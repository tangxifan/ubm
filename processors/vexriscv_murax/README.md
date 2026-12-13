<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# vexriscv_murax

Murax, a small SoC built around VexRiscv: a core, on-chip RAM, a UART, 32-bit GPIO, a timer and a JTAG debug bridge (`vexriscv.demo.Murax`).

From the VexRiscv project by Charles Papon (https://github.com/SpinalHDL/VexRiscv, MIT licence),
generated with SpinalHDL v1.10.1 from VexRiscv `457ae5c7e5c8183f0ba7c51f7f0301d05eb8ced1` using
`make vexriscv` of the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The Verilog is
copied unchanged. The timing constraints and the documentation were written for Weft under the
Apache License 2.0.

| Path | What it is |
|---|---|
| `rtl/Murax.v` | the RTL, one file; the top module `Murax` and the modules it uses, including its own copy of `VexRiscv` |
| `constraints/vexriscv_murax.sdc` | timing constraints: one clock |
| `docs/CONTEXT.md` | the architecture, the interface and how to verify the design |
| `design.json` | the manifest (see `openspec/specs/design-directory/spec.md`) |
| `CHECKSUMS.sha256` | the SHA-256 of every file |

Top module: `Murax`. It needs 4-input LUTs, flip-flops with an asynchronous reset and memory blocks for the on-chip RAM.
