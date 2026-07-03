module alu(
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

always @(posedge clk)
begin
    if (rst)
        result <= 0;
    else
        result <= sum;
end

endmodule


module top(
    input clk,
    input rst,
    input [7:0] a,
    input [7:0] b,
    output [7:0] y
);

wire [7:0] result;

alu u_alu(
    .clk(clk),
    .rst(rst),
    .a(a),
    .b(b),
    .y(result)
);

assign y = result;

endmodule