# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of conv_layer_hls: the clock ap_clk.
create_clock -period $clk_period_ns ap_clk
