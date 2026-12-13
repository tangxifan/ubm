// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// Keccak-f[1600] permutation (the core of SHA-3 and SHAKE), one round per clock cycle.
//
// state_in and state_out hold the 25 lanes of 64 bits: lane i = x + 5 * y is
// state[64*i +: 64]. A start pulse loads state_in; done is high with the permuted
// state in state_out after 24 cycles, until the next start.
module keccak_f1600 (
    input  wire          clk,
    input  wire          rst_n,
    input  wire          start,
    input  wire [1599:0] state_in,
    output reg  [1599:0] state_out,
    output reg           done
);

  reg [1599:0] a;
  reg [4:0]    round;
  reg          busy;

  function [63:0] rol(input [63:0] v, input integer n);
    rol = (n == 0) ? v : ((v << n) | (v >> (64 - n)));
  endfunction

  function [63:0] rc(input [4:0] r);
    case (r)
      5'd0:  rc = 64'h0000000000000001; 5'd1:  rc = 64'h0000000000008082;
      5'd2:  rc = 64'h800000000000808a; 5'd3:  rc = 64'h8000000080008000;
      5'd4:  rc = 64'h000000000000808b; 5'd5:  rc = 64'h0000000080000001;
      5'd6:  rc = 64'h8000000080008081; 5'd7:  rc = 64'h8000000000008009;
      5'd8:  rc = 64'h000000000000008a; 5'd9:  rc = 64'h0000000000000088;
      5'd10: rc = 64'h0000000080008009; 5'd11: rc = 64'h000000008000000a;
      5'd12: rc = 64'h000000008000808b; 5'd13: rc = 64'h800000000000008b;
      5'd14: rc = 64'h8000000000008089; 5'd15: rc = 64'h8000000000008003;
      5'd16: rc = 64'h8000000000008002; 5'd17: rc = 64'h8000000000000080;
      5'd18: rc = 64'h000000000000800a; 5'd19: rc = 64'h800000008000000a;
      5'd20: rc = 64'h8000000080008081; 5'd21: rc = 64'h8000000000008080;
      5'd22: rc = 64'h0000000080000001; default: rc = 64'h8000000080008008;
    endcase
  endfunction

  // rotation offset of lane (x, y)
  function integer rho(input integer x, input integer y);
    case (x * 5 + y)
      0: rho = 0;   1: rho = 36;  2: rho = 3;   3: rho = 41;  4: rho = 18;
      5: rho = 1;   6: rho = 44;  7: rho = 10;  8: rho = 45;  9: rho = 2;
      10: rho = 62; 11: rho = 6;  12: rho = 43; 13: rho = 15; 14: rho = 61;
      15: rho = 28; 16: rho = 55; 17: rho = 25; 18: rho = 21; 19: rho = 56;
      20: rho = 27; 21: rho = 20; 22: rho = 39; 23: rho = 8;  default: rho = 14;
    endcase
  endfunction

  reg [63:0] lane [0:24];
  reg [63:0] c [0:4];
  reg [63:0] d [0:4];
  reg [63:0] b [0:24];
  reg [1599:0] next;
  integer x, y;

  always @* begin
    for (x = 0; x < 25; x = x + 1) lane[x] = a[64*x +: 64];
    // theta
    for (x = 0; x < 5; x = x + 1)
      c[x] = lane[x] ^ lane[x+5] ^ lane[x+10] ^ lane[x+15] ^ lane[x+20];
    for (x = 0; x < 5; x = x + 1)
      d[x] = c[(x+4)%5] ^ rol(c[(x+1)%5], 1);
    // rho and pi: B[y, 2x + 3y] = rol(A[x, y] ^ D[x], rho(x, y))
    for (x = 0; x < 5; x = x + 1)
      for (y = 0; y < 5; y = y + 1)
        b[y + 5*((2*x + 3*y) % 5)] = rol(lane[x + 5*y] ^ d[x], rho(x, y));
    // chi and iota
    for (y = 0; y < 5; y = y + 1)
      for (x = 0; x < 5; x = x + 1)
        next[64*(x + 5*y) +: 64] = b[x + 5*y] ^ (~b[(x+1)%5 + 5*y] & b[(x+2)%5 + 5*y]);
    next[63:0] = next[63:0] ^ rc(round);
  end

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      a         <= 1600'b0;
      round     <= 5'd0;
      busy      <= 1'b0;
      done      <= 1'b0;
      state_out <= 1600'b0;
    end else if (start) begin
      a     <= state_in;
      round <= 5'd0;
      busy  <= 1'b1;
      done  <= 1'b0;
    end else if (busy) begin
      a     <= next;
      round <= round + 5'd1;
      if (round == 5'd23) begin
        busy      <= 1'b0;
        done      <= 1'b1;
        state_out <= next;
      end
    end
  end

endmodule
