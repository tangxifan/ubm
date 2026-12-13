# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of vexriscv_murax: one clock on io_mainClk.
create_clock -period $clk_period_ns io_mainClk
