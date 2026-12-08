module timer #(parameter integer DIV = 7)(
    input wire clk, reset, enable,
    output reg tick,
    output reg [3:0] tens, ones
);
    localparam integer WIDTH = DIV > 1 ? $clog2(DIV) : 1;
    localparam [WIDTH-1:0] LAST = WIDTH'(DIV-1);
    reg [WIDTH-1:0] phase;
    always @(posedge clk) begin
        tick <= 0;
        if (reset) begin
            phase <= 0;
            ones <= 0;
            tens <= 0;
        end else if (enable) begin
            if (phase == LAST) begin
                phase <= 0;
                tick <= 1;
                if (ones == 9) begin
                    ones <= 0;
                    tens <= (tens == 5) ? 4'd0 : tens + 4'd1;
                end else ones <= ones + 4'd1;
            end else phase <= phase + 1'b1;
        end
    end
endmodule
