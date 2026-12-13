# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of wbscope: the clocks i_data_clk, i_wb_clk.
create_clock -period $clk_period_ns i_data_clk
create_clock -period $clk_period_ns i_wb_clk
