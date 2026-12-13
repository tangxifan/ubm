# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of uberddr3: the clocks i_controller_clk, i_ddr3_clk, i_ref_clk.
create_clock -period $clk_period_ns i_controller_clk
create_clock -period $clk_period_ns i_ddr3_clk
create_clock -period $clk_period_ns i_ref_clk
