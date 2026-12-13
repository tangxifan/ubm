// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// Known-answer test of ascon_p through the Ascon-Hash digest of the empty message (Ascon v1.2,
// IV 0x00400c0000000100; the value is the first entry of the Ascon-Hash known-answer file):
// p12 on the IV, absorb the padded empty block, p12, then four output words with p12 between.
// Only p12 is exercised; the 6- and 8-round settings are not covered by a test.
`timescale 1ns / 1ps
module ascon_p_tb;
  reg clk = 0, rst_n = 0, start = 0;
  reg [3:0] rounds = 4'd12;
  reg [319:0] state_in;
  wire [319:0] state_out;
  wire done;
  integer errors = 0;
  reg [319:0] s;
  reg [255:0] digest;

  ascon_p dut (.clk(clk), .rst_n(rst_n), .start(start), .rounds(rounds), .state_in(state_in), .state_out(state_out), .done(done));

  always #5 clk = ~clk;

  task permute;
    begin
      state_in = s;
      @(negedge clk) start = 1;
      @(negedge clk) start = 0;
      wait (done);
      @(negedge clk);
      s = state_out;
    end
  endtask

  task hash_empty(input [63:0] iv, input [255:0] expected);
    integer i;
    begin
      s = {iv, 256'b0};
      permute;
      s[319:256] = s[319:256] ^ 64'h8000000000000000;
      permute;
      for (i = 0; i < 4; i = i + 1) begin
        digest[255 - 64*i -: 64] = s[319:256];
        if (i < 3) permute;
      end
      if (digest !== expected) begin
        errors = errors + 1;
        $display("FAIL: iv %h: got %h, expected %h", iv, digest, expected);
      end
    end
  endtask

  initial begin
    #22 rst_n = 1;
    hash_empty(64'h00400c0000000100, 256'h7346bc14f036e87ae03d0997913088f5f68411434b3cf8b54fa796a80d251f91);
    if (errors == 0) $display("PASS");
    $finish;
  end
endmodule
