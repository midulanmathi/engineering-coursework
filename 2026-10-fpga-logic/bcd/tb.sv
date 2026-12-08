`timescale 1ns/1ps
module tb;
    parameter integer DIV = 7;
    reg clk=0, reset=0, enable=0;
    wire tick;
    wire [3:0] tens, ones;
    integer expected_ticks=0, active=0, checks=0, carries=0, wraps=0;
    integer seed=16023, rng, i;
    reg ref_tick;
    timer #(.DIV(DIV)) dut (.*);
    always #5 clk=~clk;

    task step(input reg r, input reg en);
        integer previous;
        begin
            @(negedge clk);
            reset=r; enable=en;
            previous=(active / DIV) % 60;
            if (r) active=0;
            else if (en) active=active+1;
            expected_ticks=(active / DIV) % 60;
            ref_tick=!r && en && (active % DIV == 0);
            if (ref_tick && previous==9) carries=carries+1;
            if (ref_tick && previous==59) wraps=wraps+1;
            @(posedge clk); #1;
            checks=checks+1;
            if (tick !== ref_tick || tens !== 4'(expected_ticks/10) || ones !== 4'(expected_ticks%10))
                $fatal(1,"DIV=%0d cycle=%0d: got %0d%0d tick=%b; expected %02d tick=%b",DIV,checks,tens,ones,tick,expected_ticks,ref_tick);
        end
    endtask
    initial begin
        rng=seed;
        step(1,1);
        for(i=0;i<80*DIV;i=i+1) step(0,1);
        for(i=0;i<300*DIV;i=i+1) step(0,($urandom(rng)%5)!=0);
        step(1,0);
        for(i=0;i<3*DIV;i=i+1) step(0,1);
        if (!carries || !wraps) $fatal(1,"missing directed coverage");
        $display("PASS DIV=%0d cycles=%0d 09->10=%0d 59->00=%0d seed=%0d",DIV,checks,carries,wraps,seed);
        $finish;
    end
endmodule
