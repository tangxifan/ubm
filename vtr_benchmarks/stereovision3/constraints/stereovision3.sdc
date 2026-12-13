# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of stereovision3: the clocks tm3_clk_v0, tm3_clk_v2.
create_clock -period $clk_period_ns tm3_clk_v0
create_clock -period $clk_period_ns tm3_clk_v2
