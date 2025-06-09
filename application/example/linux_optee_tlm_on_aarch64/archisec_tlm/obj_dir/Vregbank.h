// Verilated -*- SystemC -*-
// DESCRIPTION: Verilator output: Primary design header
//
// This header should be included by all source files instantiating the design.
// The class here is then constructed to instantiate the design.
// See the Verilator manual for examples.

#ifndef _VREGBANK_H_
#define _VREGBANK_H_  // guard

#include "systemc.h"
#include "verilated_sc.h"
#include "verilated.h"

//==========

class Vregbank__Syms;

//----------

SC_MODULE(Vregbank) {
  public:
    
    // PORTS
    // The application code writes and reads these signals to
    // propagate new values into/out from the Verilated model.
    sc_in<bool> aclk;
    sc_in<bool> aresetn;
    sc_in<bool> aclken;
    sc_in<uint32_t> reg_awprot;
    sc_in<bool> reg_awvalid;
    sc_out<bool> reg_awready;
    sc_in<uint32_t> reg_wstrb;
    sc_in<bool> reg_wvalid;
    sc_out<bool> reg_wready;
    sc_out<uint32_t> reg_bresp;
    sc_out<bool> reg_bvalid;
    sc_in<bool> reg_bready;
    sc_in<uint32_t> reg_arprot;
    sc_in<bool> reg_arvalid;
    sc_out<bool> reg_arready;
    sc_out<uint32_t> reg_rresp;
    sc_out<bool> reg_rvalid;
    sc_in<bool> reg_rready;
    sc_in<uint32_t> reg_awaddr;
    sc_in<uint32_t> reg_wdata;
    sc_in<uint32_t> reg_araddr;
    sc_out<uint32_t> reg_rdata;
    sc_out<uint32_t> regbank_out[73];
    sc_in<uint32_t> regbank_in[16];
    
    // LOCAL SIGNALS
    // Internals; generally not touched by application code
    CData/*0:0*/ regbank__DOT__a4lsport_read_req;
    CData/*0:0*/ regbank__DOT__a4lsport_write_req;
    CData/*0:0*/ regbank__DOT__a4lsport_wdata_req;
    IData/*31:0*/ regbank__DOT__a4lsport_raddr;
    IData/*31:0*/ regbank__DOT__a4lsport_wdata;
    IData/*31:0*/ regbank__DOT__a4lsport_waddr;
    IData/*31:0*/ regbank__DOT__regbank[73];
    
    // LOCAL VARIABLES
    // Internals; generally not touched by application code
    CData/*0:0*/ __Vcellinp__regbank__aresetn;
    CData/*0:0*/ __Vcellinp__regbank__aclk;
    CData/*0:0*/ __Vcellinp__regbank__reg_rready;
    CData/*0:0*/ __Vcellout__regbank__reg_rvalid;
    CData/*0:0*/ __Vcellout__regbank__reg_arready;
    CData/*0:0*/ __Vcellinp__regbank__reg_arvalid;
    CData/*0:0*/ __Vcellinp__regbank__reg_bready;
    CData/*0:0*/ __Vcellout__regbank__reg_bvalid;
    CData/*0:0*/ __Vcellout__regbank__reg_wready;
    CData/*0:0*/ __Vcellinp__regbank__reg_wvalid;
    CData/*0:0*/ __Vcellout__regbank__reg_awready;
    CData/*0:0*/ __Vcellinp__regbank__reg_awvalid;
    CData/*0:0*/ __VinpClk__TOP____Vcellinp__regbank__aresetn;
    CData/*0:0*/ __Vclklast__TOP____Vcellinp__regbank__aclk;
    CData/*0:0*/ __Vclklast__TOP____VinpClk__TOP____Vcellinp__regbank__aresetn;
    CData/*0:0*/ __Vchglast__TOP____Vcellinp__regbank__aresetn;
    IData/*31:0*/ __Vcellout__regbank__reg_rdata;
    IData/*31:0*/ __Vcellinp__regbank__reg_araddr;
    IData/*31:0*/ __Vcellinp__regbank__reg_wdata;
    IData/*31:0*/ __Vcellinp__regbank__reg_awaddr;
    IData/*31:0*/ regbank__DOT____Vlvbound1;
    IData/*31:0*/ __Vcellout__regbank__regbank_out[73];
    
    // INTERNAL VARIABLES
    // Internals; generally not touched by application code
    Vregbank__Syms* __VlSymsp;  // Symbol table
    
    // CONSTRUCTORS
  private:
    VL_UNCOPYABLE(Vregbank);  ///< Copying not allowed
  public:
    SC_CTOR(Vregbank);
    virtual ~Vregbank();
    
    // API METHODS
  private:
    void eval();
  public:
    void final();
    
    // INTERNAL METHODS
  private:
    static void _eval_initial_loop(Vregbank__Syms* __restrict vlSymsp);
  public:
    void __Vconfigure(Vregbank__Syms* symsp, bool first);
  private:
    static QData _change_request(Vregbank__Syms* __restrict vlSymsp);
  public:
    static void _combo__TOP__2(Vregbank__Syms* __restrict vlSymsp);
    static void _combo__TOP__5(Vregbank__Syms* __restrict vlSymsp);
    static void _combo__TOP__7(Vregbank__Syms* __restrict vlSymsp);
  private:
    void _ctor_var_reset() VL_ATTR_COLD;
  public:
    static void _eval(Vregbank__Syms* __restrict vlSymsp);
  private:
#ifdef VL_DEBUG
    void _eval_debug_assertions();
#endif  // VL_DEBUG
  public:
    static void _eval_initial(Vregbank__Syms* __restrict vlSymsp) VL_ATTR_COLD;
    static void _eval_settle(Vregbank__Syms* __restrict vlSymsp) VL_ATTR_COLD;
    static void _sequent__TOP__3(Vregbank__Syms* __restrict vlSymsp);
    static void _sequent__TOP__4(Vregbank__Syms* __restrict vlSymsp);
    static void _sequent__TOP__6(Vregbank__Syms* __restrict vlSymsp);
    static void _settle__TOP__1(Vregbank__Syms* __restrict vlSymsp) VL_ATTR_COLD;
} VL_ATTR_ALIGNED(VL_CACHE_LINE_BYTES);

//----------


#endif  // guard
