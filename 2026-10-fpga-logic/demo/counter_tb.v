`timescale 1ns/1ps
`default_nettype none
module counter_tb;
    localparam WIDTH = 5;
    localparam MODULUS = 1 << WIDTH;
    reg clk = 0, rst = 0, en = 0, down = 0;
    wire [WIDTH-1:0] count;
    wire wrapped;
    integer expected = 0;
    integer checks = 0;
    integer next_value, i;
    reg expected_wrap;

    always #5 clk = ~clk;
    counter #(.WIDTH(WIDTH)) dut (.clk(clk), .rst(rst), .en(en),
        .down(down), .count(count), .wrapped(wrapped));

    task tick(input reset, input enable, input reverse);
        begin
            @(negedge clk);
            rst = reset;
            en = enable;
            down = reverse;
            if (reset) next_value = 0;
            else if (enable) next_value = expected + (reverse ? -1 : 1);
            else next_value = expected;
            expected_wrap = (next_value < 0 || next_value >= MODULUS);
            expected = (next_value + MODULUS) % MODULUS;
            @(posedge clk);
            #1;
            checks = checks + 1;
            if (count !== expected[WIDTH-1:0] || wrapped !== expected_wrap)
                $fatal(1, "cycle %0d: expected %0d/%b got %0d/%b", checks,
                    expected, expected_wrap, count, wrapped);
        end
    endtask

    initial begin
        tick(1,1,1);  // reset wins over both controls
        for (i=0; i<MODULUS; i=i+1) tick(0,1,0);
        tick(0,0,1);  // hold, wrap pulse must clear
        for (i=0; i<MODULUS; i=i+1) tick(0,1,1);
        tick(0,1,0);
        tick(0,0,0);  // hold a nonzero count
        tick(1,1,0);
        $display("PASS: %0d cycles (both wraps, enable hold, reset priority)", checks);
        $finish;
    end
endmodule
`default_nettype wire
