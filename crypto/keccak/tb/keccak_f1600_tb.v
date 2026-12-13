// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// Known-answer test of keccak_f1600: the SHA3-256 digests of "" and "abc" (one block each,
// padded with 0x06 ... 0x80; the expected lanes were computed with Python hashlib.sha3_256).
`timescale 1ns / 1ps
module keccak_f1600_tb;
  reg clk = 0, rst_n = 0, start = 0;
  reg [1599:0] state_in;
  wire [1599:0] state_out;
  wire done;
  integer errors = 0;

  keccak_f1600 dut (.clk(clk), .rst_n(rst_n), .start(start), .state_in(state_in), .state_out(state_out), .done(done));

  always #5 clk = ~clk;

  task check(input [63:0] lane0, input [255:0] digest);
    begin
      state_in = 1600'b0;
      state_in[63:0] = lane0;
      state_in[64*16 +: 64] = 64'h8000000000000000;
      @(negedge clk) start = 1;
      @(negedge clk) start = 0;
      wait (done);
      @(negedge clk);
      if (state_out[255:0] !== digest) begin
        errors = errors + 1;
        $display("FAIL: lane0 %h: got %h, expected %h", lane0, state_out[255:0], digest);
      end
    end
  endtask

  initial begin
    #22 rst_n = 1;
    check(64'h0000000000000006,
          {64'h4a43f8804b0ad882, 64'hfa493be44dff80f5, 64'h62d661a05647c151, 64'h66d71ebff8c6ffa7});
    check(64'h0000000006636261,
          {64'h3215431145e2bf46, 64'h5b529d3e6e085f85, 64'hbd90d36b2d175c04, 64'hb225e24fa75d983a});
    if (errors == 0) $display("PASS");
    $finish;
  end
endmodule
