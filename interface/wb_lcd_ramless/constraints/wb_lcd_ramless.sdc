# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of wb_lcd_ramless: the clock wb_clk_i.
create_clock -period $clk_period_ns wb_clk_i
