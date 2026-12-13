// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// Speck128/128 block cipher, encryption only, one round per clock cycle.
// The round keys are computed on the fly, so no key memory is needed.
//
// Word order follows the Speck paper: key = {l0, k0}, block = {x, y}.
// A start pulse loads key and block; done is high with the result in ct
// after 32 rounds, until the next start.
module speck128_128 (
    input  wire         clk,
    input  wire         rst_n,
    input  wire         start,
    input  wire [127:0] key,
    input  wire [127:0] pt,
    output reg  [127:0] ct,
    output reg          done
);

  reg [63:0] x, y, k, l;
  reg [5:0]  cnt;
  reg        busy;

  wire [63:0] x_next = (({x[7:0], x[63:8]}) + y) ^ k;
  wire [63:0] y_next = ({y[60:0], y[63:61]}) ^ x_next;
  wire [63:0] l_next = (k + {l[7:0], l[63:8]}) ^ {58'b0, cnt};
  wire [63:0] k_next = ({k[60:0], k[63:61]}) ^ l_next;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      x    <= 64'b0;
      y    <= 64'b0;
      k    <= 64'b0;
      l    <= 64'b0;
      cnt  <= 6'd0;
      busy <= 1'b0;
      done <= 1'b0;
      ct   <= 128'b0;
    end else if (start) begin
      x    <= pt[127:64];
      y    <= pt[63:0];
      l    <= key[127:64];
      k    <= key[63:0];
      cnt  <= 6'd0;
      busy <= 1'b1;
      done <= 1'b0;
    end else if (busy) begin
      x   <= x_next;
      y   <= y_next;
      l   <= l_next;
      k   <= k_next;
      cnt <= cnt + 6'd1;
      if (cnt == 6'd31) begin
        busy <= 1'b0;
        done <= 1'b1;
        ct   <= {x_next, y_next};
      end
    end
  end

endmodule
