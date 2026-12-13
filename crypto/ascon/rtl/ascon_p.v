// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// Ascon permutation p (6, 8 or 12 rounds), one round per clock cycle.
//
// The state is five 64-bit words, state[319:256] = x0 down to state[63:0] = x4.
// A start pulse loads state_in; rounds selects 6, 8 or 12. done is high with the permuted
// state in state_out after that many cycles, until the next start. Sponge control (the IV,
// absorbing and squeezing, as in Ascon-Hash or Ascon-AEAD) belongs to the user of the core.
module ascon_p (
    input  wire         clk,
    input  wire         rst_n,
    input  wire         start,
    input  wire [3:0]   rounds,
    input  wire [319:0] state_in,
    output reg  [319:0] state_out,
    output reg          done
);

  reg [63:0] x0, x1, x2, x3, x4;
  reg [3:0]  r;      // index of the round constant, 0 to 11
  reg        busy;

  function [63:0] ror(input [63:0] v, input integer n);
    ror = (v >> n) | (v << (64 - n));
  endfunction

  // round constant: ((15 - r) << 4) | r
  wire [7:0] c = {~r, r};

  // constant addition and substitution layer
  wire [63:0] a2 = x2 ^ {56'b0, c};
  wire [63:0] b0 = x0 ^ x4;
  wire [63:0] b4 = x4 ^ x3;
  wire [63:0] b2 = a2 ^ x1;
  wire [63:0] b1 = x1, b3 = x3;
  wire [63:0] d0 = b0 ^ (~b1 & b2);
  wire [63:0] d1 = b1 ^ (~b2 & b3);
  wire [63:0] d2 = b2 ^ (~b3 & b4);
  wire [63:0] d3 = b3 ^ (~b4 & b0);
  wire [63:0] d4 = b4 ^ (~b0 & b1);
  wire [63:0] e1 = d1 ^ d0;
  wire [63:0] e0 = d0 ^ d4;
  wire [63:0] e3 = d3 ^ d2;
  wire [63:0] e2 = ~d2;
  wire [63:0] e4 = d4;

  // linear diffusion layer
  wire [63:0] n0 = e0 ^ ror(e0, 19) ^ ror(e0, 28);
  wire [63:0] n1 = e1 ^ ror(e1, 61) ^ ror(e1, 39);
  wire [63:0] n2 = e2 ^ ror(e2, 1)  ^ ror(e2, 6);
  wire [63:0] n3 = e3 ^ ror(e3, 10) ^ ror(e3, 17);
  wire [63:0] n4 = e4 ^ ror(e4, 7)  ^ ror(e4, 41);

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      {x0, x1, x2, x3, x4} <= 320'b0;
      r         <= 4'd0;
      busy      <= 1'b0;
      done      <= 1'b0;
      state_out <= 320'b0;
    end else if (start) begin
      {x0, x1, x2, x3, x4} <= state_in;
      r    <= 4'd12 - rounds;
      busy <= 1'b1;
      done <= 1'b0;
    end else if (busy) begin
      {x0, x1, x2, x3, x4} <= {n0, n1, n2, n3, n4};
      r <= r + 4'd1;
      if (r == 4'd11) begin
        busy      <= 1'b0;
        done      <= 1'b1;
        state_out <= {n0, n1, n2, n3, n4};
      end
    end
  end

endmodule
