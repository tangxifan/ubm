<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# vexriscv_full

VexRiscv RISC-V core in its full configuration (`GenFull`).

From the VexRiscv project by Charles Papon (https://github.com/SpinalHDL/VexRiscv, MIT licence),
generated with SpinalHDL v1.10.1 from VexRiscv `457ae5c7e5c8183f0ba7c51f7f0301d05eb8ced1` using
`make vexriscv` of the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The Verilog is
copied unchanged. The timing constraints and the documentation were written for Weft under the
Apache License 2.0.

| Path | What it is |
|---|---|
| `rtl/VexRiscv.v` | the RTL, one file; modules `VexRiscv`, `DataCache` and `InstructionCache` |
| `constraints/vexriscv_full.sdc` | timing constraints: one clock |
| `docs/CONTEXT.md` | the architecture, the interface and how to verify the design |
| `design.json` | the manifest (see `openspec/specs/design-directory/spec.md`) |
| `CHECKSUMS.sha256` | the SHA-256 of every file |

Top module: `VexRiscv`. It needs 4-input LUTs, flip-flops with an asynchronous reset, memory blocks for the caches and multipliers.
