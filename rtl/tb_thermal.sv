module tb;
logic clk=0,reset=1,valid=1;logic [7:0] temp=25;logic throttle;
thermal_guard dut(clk,reset,valid,temp,throttle);
always #5 clk=~clk;
task step;begin @(posedge clk);#1;end endtask
initial begin step();reset=0;step();if(throttle)$fatal;temp=95;step();if(!throttle)$fatal;temp=85;step();if(!throttle)$fatal;temp=79;step();if(throttle)$fatal;valid=0;step();if(!throttle)$fatal;$finish;end
endmodule
