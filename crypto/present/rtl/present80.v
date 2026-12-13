// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// PRESENT-80 lightweight block cipher, encryption only, one round per clock cycle.
// 31 rounds plus the final round-key addition. The round keys are computed on the fly.
//
// A start pulse loads key and block; done is high with the result in ct after
// 32 cycles, until the next start.
module present80 (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        start,
    input  wire [79:0] key,
    input  wire [63:0] pt,
    output reg  [63:0] ct,
    output reg         done
);

  function [3:0] sbox(input [3:0] a);
    case (a)
      4'h0: sbox = 4'hC; 4'h1: sbox = 4'h5; 4'h2: sbox = 4'h6; 4'h3: sbox = 4'hB;
      4'h4: sbox = 4'h9; 4'h5: sbox = 4'h0; 4'h6: sbox = 4'hA; 4'h7: sbox = 4'hD;
      4'h8: sbox = 4'h3; 4'h9: sbox = 4'hE; 4'hA: sbox = 4'hF; 4'hB: sbox = 4'h8;
      4'hC: sbox = 4'h4; 4'hD: sbox = 4'h7; 4'hE: sbox = 4'h1; default: sbox = 4'h2;
    endcase
  endfunction

  reg [63:0] state;
  reg [79:0] kreg;
  reg [5:0]  cnt;  // round number, 1 to 31; 32 is the final key addition
  reg        busy;

  // addRoundKey, sBoxLayer
  wire [63:0] added = state ^ kreg[79:16];
  reg  [63:0] subbed;
  integer i;
  always @* begin
    for (i = 0; i < 16; i = i + 1) subbed[4*i +: 4] = sbox(added[4*i +: 4]);
  end

  // pLayer: bit i moves to bit 16*i mod 63; bit 63 stays
  reg [63:0] permed;
  integer j;
  always @* begin
    for (j = 0; j < 63; j = j + 1) permed[(16*j) % 63] = subbed[j];
    permed[63] = subbed[63];
  end

  // key schedule: rotate left by 61, S-box on the top nibble, XOR the round number into bits 19:15
  wire [79:0] rot = {kreg[18:0], kreg[79:19]};
  wire [79:0] kupd = {sbox(rot[79:76]), rot[75:20], rot[19:15] ^ cnt[4:0], rot[14:0]};

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      state <= 64'b0;
      kreg  <= 80'b0;
      cnt   <= 6'd0;
      busy  <= 1'b0;
      done  <= 1'b0;
      ct    <= 64'b0;
    end else if (start) begin
      state <= pt;
      kreg  <= key;
      cnt   <= 6'd1;
      busy  <= 1'b1;
      done  <= 1'b0;
    end else if (busy) begin
      if (cnt == 6'd32) begin
        busy <= 1'b0;
        done <= 1'b1;
        ct   <= added;
      end else begin
        state <= permed;
        kreg  <= kupd;
        cnt   <= cnt + 6'd1;
      end
    end
  end

endmodule
