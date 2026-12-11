module thermal_guard #(parameter HIGH=90,LOW=80)(input logic clk,reset,sensor_valid,input logic [7:0] temperature,output logic throttle);
always_ff @(posedge clk)begin
 if(reset)throttle<=1;
 else if(!sensor_valid||temperature>=HIGH)throttle<=1;
 else if(temperature<=LOW)throttle<=0;
end
endmodule
