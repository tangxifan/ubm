# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of verilog_spi: the clocks WF_CLK, SIGNAL_CLOCK_IN.
create_clock -period $clk_period_ns WF_CLK
create_clock -period $clk_period_ns SIGNAL_CLOCK_IN
