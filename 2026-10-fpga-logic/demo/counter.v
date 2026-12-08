`default_nettype none
module counter #(
    parameter WIDTH = 5
)(
    input wire clk,
    input wire rst,
    input wire en,
    input wire down,
    output reg [WIDTH-1:0] count,
    output reg wrapped
);
    localparam [WIDTH-1:0] ONE = {{(WIDTH-1){1'b0}}, 1'b1};

    always @(posedge clk) begin
        wrapped <= 1'b0;
        if (rst) begin
            count <= {WIDTH{1'b0}};
        end else if (en) begin
            if (down) begin
                wrapped <= ~(|count);
                count <= count - ONE;
            end else begin
                wrapped <= &count;
                count <= count + ONE;
            end
        end
    end
endmodule
`default_nettype wire
