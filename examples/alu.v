module alu (
    input clk,
    input rst,
    input [7:0] a,
    input [7:0] b,
    output [7:0] y
);

wire [7:0] sum;
wire enable;

reg [7:0] result;

assign sum = a + b;
assign y = result;

always @(posedge clk) begin
    if (rst)
        result <= 8'd0;
    else if (enable)
        result <= sum;
end

endmodule