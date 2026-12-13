<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# blob_merge: context

## What it is

Image processing: merges run-length-encoded blobs. One of the Verilog benchmark circuits of VTR (Verilog-to-Routing), copied unchanged from `vtr_flow/benchmarks/verilog/blob_merge.v` of https://github.com/verilog-to-routing/vtr-verilog-to-routing at revision `df86e1c245b9c40cedeb37af90221fdaf9fc6ca9`. The file has 2 modules; the top is `RLE_BlobMerging`. License: `LicenseRef-vtr-benchmark`.

## Interface

Clock: `clk`.
Reset: `iReset`.
Inputs: `iReadFifoEmpty`, `iReadFifoData`, `iWriteFifoFull`.
Outputs: `oReadFifoRequest`, `oWriteBlobData`, `oWriteRequest`, `oAvgSizeXaxis`, `oAvgSizeYaxis`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s RLE_BlobMerging rtl/blob_merge.v
```

There is no testbench in this directory.


## Notes for changes

- Do not edit the copied file: its source is the VTR repository.
- `constraints/blob_merge.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the authors.
