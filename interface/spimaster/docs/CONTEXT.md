<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# spimaster: context

## What it is

SPI master for SD cards with a WISHBONE bus interface. From the micro benchmark suite ubm (https://github.com/tangxifan/ubm). The RTL is copied unchanged; the license is `LGPL-2.1-or-later`. The top module is `spiMaster`, among 15 RTL files.

## Interface

Clock: `clk_i`.
Reset: `rst_i`.
Inputs: `address_i`, `data_i`, `strobe_i`, `we_i`, `spiSysClk`, `spiDataIn`.
Outputs: `data_o`, `ack_o`, `spiClkOut`, `spiDataOut`, `spiCS_n`.
The full list, with widths, is in `design.json`.

## How to verify

The RTL compiles with Icarus Verilog:

```
iverilog -g2005 -t null -s spiMaster -I rtl rtl/ctrlStsRegBI.v rtl/initSD.v rtl/readWriteSDBlock.v rtl/readWriteSPIWireData.v rtl/sendCmd.v rtl/sm_RxFifo.v rtl/sm_RxFifoBI.v rtl/sm_TxFifo.v rtl/sm_TxFifoBI.v rtl/sm_dpMem_dc.v rtl/sm_fifoRTL.v rtl/spiCtrl.v rtl/spiMaster.v rtl/spiMasterWishBoneBI.v rtl/spiTxRxData.v
```
The testbench `testHarness` did not compile with Icarus Verilog when this directory was made.

## Notes for changes

- Do not edit the copied files here: the ubm Makefile (or the upstream project) is their source.
- `constraints/spimaster.sdc` uses `$clk_period_ns`, with a default of 10 ns that is an assumption, not a figure from the author.
