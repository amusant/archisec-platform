module regbank( aclk,aresetn,aclken,reg_awaddr,reg_awprot,reg_awvalid,reg_awready,
								reg_wdata,reg_wstrb,reg_wvalid,reg_wready,
								reg_bresp,reg_bvalid,reg_bready,
								reg_araddr,reg_arprot,reg_arvalid,reg_arready,
								reg_rdata,reg_rresp,reg_rvalid,reg_rready,
								regbank_out,regbank_in);

parameter aw=32;
parameter dw=32;
parameter NFILTERS=32;
/*global*/
input wire aclk;
input wire aresetn;
input wire aclken;
/*axi4-lite reg*/
   // Write Address Channel
input wire    [aw-1:0] reg_awaddr;
input wire    [2:0] reg_awprot;
input wire    reg_awvalid;
output wire    reg_awready;

   // Write Channel
input wire    [dw-1:0] reg_wdata;
input wire    [dw/8-1:0] reg_wstrb;
input wire    reg_wvalid;
output wire   reg_wready;

   // Write Response Channel
output wire   [1:0] reg_bresp;
output reg   reg_bvalid;
input  wire  reg_bready;

   // Read Address Channel
input wire   [aw-1:0] reg_araddr;
input wire   [2:0] reg_arprot;
input wire   reg_arvalid;
output wire   reg_arready;

   // Read Channel
output reg    [dw-1:0] reg_rdata;
output wire    [1:0] reg_rresp;
output reg    reg_rvalid;
input  wire   reg_rready;

// register outputs as pins
output wire [31:0] regbank_out[0:2*NFILTERS+8];
input wire [31:0] regbank_in[0:15];

//REG 0-31: ALPHA
//REG 32-63: BETA
//REG 64: TRIPCOUNT
//REG 65: ITER_COUNT
//REG 66: START
reg [31:0] regbank [0:2*NFILTERS+8];//='{2*NFILTERS+3{0}};
reg [31:0] regbank_read [0:15];//='{2*NFILTERS+3{0}};

//`pragma protect begin
/*======================================================*/
/* SLAVE PORT						*/
/*======================================================*/
reg a4lsport_read_req,a4lsport_write_req,a4lsport_wdata_req;
reg [31:0] a4lsport_raddr, a4lsport_wdata, a4lsport_waddr,counter,counter_w;
integer j;

assign regbank_out[0:2*NFILTERS+8] = regbank[0:2*NFILTERS+8];
assign regbank_read= regbank_in;
assign reg_rresp='0;
assign reg_bresp='0;
assign reg_arready=!a4lsport_read_req;
assign reg_awready=!a4lsport_write_req;
assign reg_wready=!a4lsport_wdata_req;
assign ARREADY_sig = !a4lsport_read_req;
assign AWREADY_sig = !a4lsport_write_req;
assign WREADY_sig = !a4lsport_wdata_req;

always@(posedge aclk) begin
	if(!aresetn)  begin
		a4lsport_read_req<= 1'b0;
		a4lsport_raddr<=1'b0;
	end else if (reg_arvalid & reg_arready) begin
		a4lsport_read_req<= 1'b1;
		a4lsport_raddr<=reg_araddr >> 2;
	end else if (reg_rvalid & reg_rready) begin
		a4lsport_read_req<=1'b0;
		a4lsport_raddr<=32'b0;
	end
end
always@(posedge aclk) begin
	if(!aresetn) begin 
		a4lsport_write_req<= 1'b0;
		a4lsport_waddr<=0;
	end else if (reg_awvalid & reg_awready) begin
		a4lsport_write_req<=1'b1;
		a4lsport_waddr<=reg_awaddr >> 2;
	end else if (reg_bvalid & reg_bready) begin
		a4lsport_write_req<=1'b0;
		a4lsport_waddr<=0;
	end
end
always@(posedge aclk) begin
	if(!aresetn) 
		a4lsport_wdata_req<= 1'b0;
	else if (reg_wvalid & reg_wready) begin
		a4lsport_wdata_req<=1'b1;
		a4lsport_wdata<=reg_wdata;
	end else if (reg_bvalid & reg_bready) begin
		a4lsport_wdata_req<=1'b0;
		a4lsport_wdata<=reg_wdata;
	end
end

always@* begin
	if (a4lsport_read_req) begin
		reg_rvalid= 1'b1;
		if (a4lsport_raddr < 2*NFILTERS+8) 
			reg_rdata=regbank[a4lsport_raddr];
		else
			reg_rdata=32'hDEADBEEF;
		//	reg_rdata=regbank_read[a4lsport_raddr-2*NFILTERS-8];
	end else begin
		reg_rvalid= 1'b0;
		reg_rdata='0;
	end
end

always@* begin
	if (a4lsport_write_req & a4lsport_wdata_req ) begin
		reg_bvalid= 1'b1;
		//regbank[a4lsport_waddr]<=reg_WDATA;
		//if(regbank[1]==1 && (counter== regbank[5]-regbank[4]))
		//regbank[1]<='0;
	end else begin
		reg_bvalid= 1'b0;
		//if (regbank[1]==1 && (counter== regbank[5]-regbank[4]))
		//regbank[1]<='0;
	end
end

always@(posedge aclk or negedge aresetn)  begin
	if(!aresetn) begin
		for(j=0; j<2*NFILTERS;j=j+1)
			regbank[j]<='0;
		regbank[2*NFILTERS]<=16'd4; //initial value for trip count
		regbank[2*NFILTERS+1]<=16'd2; // initial value for iteration count
		regbank[2*NFILTERS+2]<=16'd0; // commit register
		regbank[2*NFILTERS+3]<=16'd0; //clken register
		regbank[2*NFILTERS+4]<=16'd1; //resetn_dotp register
		regbank[2*NFILTERS+5]<=16'd0; //conv_only register
		regbank[2*NFILTERS+6]<=16'd0; //skip_relu register
		regbank[2*NFILTERS+7]<=16'd0; //deactivate dotp (emits tkeep 0x0) 
		regbank[2*NFILTERS+8]<=16'd0; //put teh core in load weights mode
	//if(regbank[1]==1 && (counter > 0))
	//	regbank[1]<='0;
	end else if (a4lsport_write_req & a4lsport_wdata_req ) begin
		if (a4lsport_waddr < 2*NFILTERS+9) 
			regbank[a4lsport_waddr]<=a4lsport_wdata;
	end
end
endmodule
