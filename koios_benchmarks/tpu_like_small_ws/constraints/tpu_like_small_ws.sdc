# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of tpu_like_small_ws: the clock clk, clk_mem.
create_clock -period $clk_period_ns clk
create_clock -period $clk_period_ns clk_mem
