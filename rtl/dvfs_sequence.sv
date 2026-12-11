module dvfs_sequence(input logic clk,reset,request,up,voltage_ack,clock_ack,output logic voltage_change,clock_change,busy);
typedef enum logic [2:0]{IDLE,VUP,FUP,FDOWN,VDOWN} state_t;
state_t state;
assign voltage_change=state==VUP||state==VDOWN;
assign clock_change=state==FUP||state==FDOWN;
assign busy=state!=IDLE;
always_ff @(posedge clk)begin
 if(reset)state<=IDLE;
 else case(state)
 IDLE:if(request)state<=up?VUP:FDOWN;
 VUP:if(voltage_ack)state<=FUP;
 FUP:if(clock_ack)state<=IDLE;
 FDOWN:if(clock_ack)state<=VDOWN;
 VDOWN:if(voltage_ack)state<=IDLE;
 default:state<=IDLE;
 endcase
end
endmodule
