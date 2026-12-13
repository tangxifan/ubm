# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 The Weft Authors
#
# Timing constraints of gemm_layer: the clock s00_axi_aclk.
create_clock -period $clk_period_ns s00_axi_aclk
