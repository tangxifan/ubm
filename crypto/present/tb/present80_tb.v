// SPDX-License-Identifier: MIT
// Copyright 2026 The Weft Authors
//
// Known-answer test of present80 (the four test vectors of the PRESENT paper, appendix 1).
`timescale 1ns / 1ps
module present80_tb;
  reg clk = 0, rst_n = 0, start = 0;
  reg [79:0] key;
  reg [63:0] pt;
  wire [63:0] ct;
  wire done;
  integer errors = 0;

  present80 dut (.clk(clk), .rst_n(rst_n), .start(start), .key(key), .pt(pt), .ct(ct), .done(done));

  always #5 clk = ~clk;

  task check(input [79:0] k, input [63:0] p, input [63:0] expected);
    begin
      key = k;
      pt = p;
      @(negedge clk) start = 1;
      @(negedge clk) start = 0;
      wait (done);
      @(negedge clk);
      if (ct !== expected) begin
        errors = errors + 1;
        $display("FAIL: key %h pt %h: ct %h, expected %h", k, p, ct, expected);
      end
    end
  endtask

  initial begin
    #22 rst_n = 1;
    check(80'h0, 64'h0, 64'h5579c1387b228445);
    check({80{1'b1}}, 64'h0, 64'he72c46c0f5945049);
    check(80'h0, {64{1'b1}}, 64'ha112ffc72f68417b);
    check({80{1'b1}}, {64{1'b1}}, 64'h3333dcd3213210d2);
    if (errors == 0) $display("PASS");
    $finish;
  end
endmodule
