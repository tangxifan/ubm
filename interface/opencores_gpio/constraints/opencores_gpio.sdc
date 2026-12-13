# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of opencores_gpio: the clocks wb_clk_i, clk_pad_i.
create_clock -period $clk_period_ns wb_clk_i
create_clock -period $clk_period_ns clk_pad_i
