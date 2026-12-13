// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// Known-answer test of speck128_128 (test vector of the Speck paper, appendix C).
`timescale 1ns / 1ps
module speck128_128_tb;
  reg clk = 0, rst_n = 0, start = 0;
  reg [127:0] key, pt;
  wire [127:0] ct;
  wire done;

  speck128_128 dut (.clk(clk), .rst_n(rst_n), .start(start), .key(key), .pt(pt), .ct(ct), .done(done));

  always #5 clk = ~clk;

  initial begin
    key = 128'h0f0e0d0c0b0a09080706050403020100;
    pt  = 128'h6c617669757165207469206564616d20;
    #22 rst_n = 1;
    @(negedge clk) start = 1;
    @(negedge clk) start = 0;
    wait (done);
    @(negedge clk);
    if (ct === 128'ha65d9851797832657860fedf5c570d18) begin
      $display("PASS");
    end else begin
      $display("FAIL: ct = %h", ct);
    end
    $finish;
  end
endmodule
