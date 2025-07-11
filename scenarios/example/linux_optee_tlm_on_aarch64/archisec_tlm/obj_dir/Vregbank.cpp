// Verilated -*- SystemC -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vregbank.h for the primary calling header

#include "Vregbank.h"
#include "Vregbank__Syms.h"

//==========

VL_SC_CTOR_IMP(Vregbank) {
    Vregbank__Syms* __restrict vlSymsp = __VlSymsp = new Vregbank__Syms(this, name());
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Sensitivities on all clocks and combo inputs
    SC_METHOD(eval);
    sensitive << aclk;
    sensitive << aresetn;
    sensitive << reg_awaddr;
    sensitive << reg_awvalid;
    sensitive << reg_wdata;
    sensitive << reg_wvalid;
    sensitive << reg_bready;
    sensitive << reg_araddr;
    sensitive << reg_arvalid;
    sensitive << reg_rready;
    
    // Reset internal values
    
    // Reset structure values
    _ctor_var_reset();
}

void Vregbank::__Vconfigure(Vregbank__Syms* vlSymsp, bool first) {
    if (0 && first) {}  // Prevent unused
    this->__VlSymsp = vlSymsp;
}

Vregbank::~Vregbank() {
    delete __VlSymsp; __VlSymsp=NULL;
}

void Vregbank::eval() {
    VL_DEBUG_IF(VL_DBG_MSGF("+++++TOP Evaluate Vregbank::eval\n"); );
    Vregbank__Syms* __restrict vlSymsp = this->__VlSymsp;  // Setup global symbol table
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
#ifdef VL_DEBUG
    // Debug assertions
    _eval_debug_assertions();
#endif  // VL_DEBUG
    // Initialize
    if (VL_UNLIKELY(!vlSymsp->__Vm_didInit)) _eval_initial_loop(vlSymsp);
    // Evaluate till stable
    int __VclockLoop = 0;
    QData __Vchange = 1;
    do {
        VL_DEBUG_IF(VL_DBG_MSGF("+ Clock loop\n"););
        _eval(vlSymsp);
        if (VL_UNLIKELY(++__VclockLoop > 100)) {
            // About to fail, so enable debug to see what's not settling.
            // Note you must run make with OPT=-DVL_DEBUG for debug prints.
            int __Vsaved_debug = Verilated::debug();
            Verilated::debug(1);
            __Vchange = _change_request(vlSymsp);
            Verilated::debug(__Vsaved_debug);
            VL_FATAL_MT("regbank.sv", 1, "",
                "Verilated model didn't converge\n"
                "- See DIDNOTCONVERGE in the Verilator manual");
        } else {
            __Vchange = _change_request(vlSymsp);
        }
    } while (VL_UNLIKELY(__Vchange));
}

void Vregbank::_eval_initial_loop(Vregbank__Syms* __restrict vlSymsp) {
    vlSymsp->__Vm_didInit = true;
    _eval_initial(vlSymsp);
    // Evaluate till stable
    int __VclockLoop = 0;
    QData __Vchange = 1;
    do {
        _eval_settle(vlSymsp);
        _eval(vlSymsp);
        if (VL_UNLIKELY(++__VclockLoop > 100)) {
            // About to fail, so enable debug to see what's not settling.
            // Note you must run make with OPT=-DVL_DEBUG for debug prints.
            int __Vsaved_debug = Verilated::debug();
            Verilated::debug(1);
            __Vchange = _change_request(vlSymsp);
            Verilated::debug(__Vsaved_debug);
            VL_FATAL_MT("regbank.sv", 1, "",
                "Verilated model didn't DC converge\n"
                "- See DIDNOTCONVERGE in the Verilator manual");
        } else {
            __Vchange = _change_request(vlSymsp);
        }
    } while (VL_UNLIKELY(__Vchange));
}

void Vregbank::_settle__TOP__1(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_settle__TOP__1\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Variables
    IData/*31:0*/ __Vilp;
    // Body
    VL_ASSIGN_SII(2,vlTOPp->reg_rresp, 0U);
    VL_ASSIGN_SII(2,vlTOPp->reg_bresp, 0U);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__aclk, vlTOPp->aclk);
    VL_ASSIGN_ISI(32,vlTOPp->__Vcellinp__regbank__reg_araddr, vlTOPp->reg_araddr);
    __Vilp = 0U;
    while ((__Vilp <= 0x48U)) {
        vlTOPp->__Vcellout__regbank__regbank_out[__Vilp] 
            = vlTOPp->regbank__DOT__regbank[__Vilp];
        __Vilp = ((IData)(1U) + __Vilp);
    }
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_rready, vlTOPp->reg_rready);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_arvalid, vlTOPp->reg_arvalid);
    VL_ASSIGN_ISI(32,vlTOPp->__Vcellinp__regbank__reg_wdata, vlTOPp->reg_wdata);
    VL_ASSIGN_ISI(32,vlTOPp->__Vcellinp__regbank__reg_awaddr, vlTOPp->reg_awaddr);
    VL_ASSIGN_SII(1,vlTOPp->reg_arready, (1U & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_read_req))));
    vlTOPp->__Vcellout__regbank__reg_arready = (1U 
                                                & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_read_req)));
    vlTOPp->__Vcellout__regbank__reg_rvalid = vlTOPp->regbank__DOT__a4lsport_read_req;
    vlTOPp->__Vcellout__regbank__reg_rdata = ((IData)(vlTOPp->regbank__DOT__a4lsport_read_req)
                                               ? ((0x48U 
                                                   > vlTOPp->regbank__DOT__a4lsport_raddr)
                                                   ? 
                                                  ((0x48U 
                                                    >= 
                                                    (0x7fU 
                                                     & vlTOPp->regbank__DOT__a4lsport_raddr))
                                                    ? 
                                                   vlTOPp->regbank__DOT__regbank
                                                   [
                                                   (0x7fU 
                                                    & vlTOPp->regbank__DOT__a4lsport_raddr)]
                                                    : 0U)
                                                   : 0xdeadbeefU)
                                               : 0U);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__aresetn, vlTOPp->aresetn);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_bready, vlTOPp->reg_bready);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_wvalid, vlTOPp->reg_wvalid);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_awvalid, vlTOPp->reg_awvalid);
    VL_ASSIGN_SII(1,vlTOPp->reg_wready, (1U & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req))));
    VL_ASSIGN_SII(1,vlTOPp->reg_awready, (1U & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_write_req))));
    vlTOPp->__Vcellout__regbank__reg_awready = (1U 
                                                & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_write_req)));
    vlTOPp->__Vcellout__regbank__reg_wready = (1U & 
                                               (~ (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req)));
    vlTOPp->__Vcellout__regbank__reg_bvalid = ((IData)(vlTOPp->regbank__DOT__a4lsport_write_req) 
                                               & (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req));
    __Vilp = 0U;
    while ((__Vilp <= 0x48U)) {
        VL_ASSIGN_SII(32,vlTOPp->regbank_out[__Vilp], 
                      vlTOPp->__Vcellout__regbank__regbank_out
                      [__Vilp]);
        __Vilp = ((IData)(1U) + __Vilp);
    }
    VL_ASSIGN_SII(1,vlTOPp->reg_rvalid, vlTOPp->__Vcellout__regbank__reg_rvalid);
    VL_ASSIGN_SII(32,vlTOPp->reg_rdata, vlTOPp->__Vcellout__regbank__reg_rdata);
    VL_ASSIGN_SII(1,vlTOPp->reg_bvalid, vlTOPp->__Vcellout__regbank__reg_bvalid);
}

VL_INLINE_OPT void Vregbank::_combo__TOP__2(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_combo__TOP__2\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__aclk, vlTOPp->aclk);
}

VL_INLINE_OPT void Vregbank::_sequent__TOP__3(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_sequent__TOP__3\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    if (vlTOPp->__Vcellinp__regbank__aresetn) {
        if (((IData)(vlTOPp->__Vcellinp__regbank__reg_arvalid) 
             & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_read_req)))) {
            vlTOPp->regbank__DOT__a4lsport_raddr = 
                (vlTOPp->__Vcellinp__regbank__reg_araddr 
                 >> 2U);
        } else {
            if (((IData)(vlTOPp->__Vcellout__regbank__reg_rvalid) 
                 & (IData)(vlTOPp->__Vcellinp__regbank__reg_rready))) {
                vlTOPp->regbank__DOT__a4lsport_raddr = 0U;
            }
        }
    } else {
        vlTOPp->regbank__DOT__a4lsport_raddr = 0U;
    }
    if (vlTOPp->__Vcellinp__regbank__aresetn) {
        if (((IData)(vlTOPp->__Vcellinp__regbank__reg_arvalid) 
             & (IData)(vlTOPp->__Vcellout__regbank__reg_arready))) {
            vlTOPp->regbank__DOT__a4lsport_read_req = 1U;
        } else {
            if (((IData)(vlTOPp->__Vcellout__regbank__reg_rvalid) 
                 & (IData)(vlTOPp->__Vcellinp__regbank__reg_rready))) {
                vlTOPp->regbank__DOT__a4lsport_read_req = 0U;
            }
        }
    } else {
        vlTOPp->regbank__DOT__a4lsport_read_req = 0U;
    }
    VL_ASSIGN_SII(1,vlTOPp->reg_arready, (1U & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_read_req))));
    vlTOPp->__Vcellout__regbank__reg_arready = (1U 
                                                & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_read_req)));
    vlTOPp->__Vcellout__regbank__reg_rvalid = vlTOPp->regbank__DOT__a4lsport_read_req;
    VL_ASSIGN_SII(1,vlTOPp->reg_rvalid, vlTOPp->__Vcellout__regbank__reg_rvalid);
}

VL_INLINE_OPT void Vregbank::_sequent__TOP__4(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_sequent__TOP__4\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Variables
    CData/*6:0*/ __Vdlyvdim0__regbank__DOT__regbank__v0;
    CData/*0:0*/ __Vdlyvset__regbank__DOT__regbank__v0;
    CData/*0:0*/ __Vdlyvset__regbank__DOT__regbank__v1;
    IData/*31:0*/ __Vdlyvval__regbank__DOT__regbank__v0;
    IData/*31:0*/ __Vilp;
    // Body
    __Vdlyvset__regbank__DOT__regbank__v0 = 0U;
    __Vdlyvset__regbank__DOT__regbank__v1 = 0U;
    if (vlTOPp->__Vcellinp__regbank__aresetn) {
        if (((IData)(vlTOPp->regbank__DOT__a4lsport_write_req) 
             & (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req))) {
            if ((0x49U > vlTOPp->regbank__DOT__a4lsport_waddr)) {
                vlTOPp->regbank__DOT____Vlvbound1 = vlTOPp->regbank__DOT__a4lsport_wdata;
                if ((0x48U >= (0x7fU & vlTOPp->regbank__DOT__a4lsport_waddr))) {
                    __Vdlyvval__regbank__DOT__regbank__v0 
                        = vlTOPp->regbank__DOT____Vlvbound1;
                    __Vdlyvset__regbank__DOT__regbank__v0 = 1U;
                    __Vdlyvdim0__regbank__DOT__regbank__v0 
                        = (0x7fU & vlTOPp->regbank__DOT__a4lsport_waddr);
                }
            }
        }
    } else {
        __Vdlyvset__regbank__DOT__regbank__v1 = 1U;
    }
    if (__Vdlyvset__regbank__DOT__regbank__v0) {
        vlTOPp->regbank__DOT__regbank[__Vdlyvdim0__regbank__DOT__regbank__v0] 
            = __Vdlyvval__regbank__DOT__regbank__v0;
    }
    if (__Vdlyvset__regbank__DOT__regbank__v1) {
        __Vilp = 0U;
        while ((__Vilp <= 0x3fU)) {
            vlTOPp->regbank__DOT__regbank[__Vilp] = 0U;
            __Vilp = ((IData)(1U) + __Vilp);
        }
        vlTOPp->regbank__DOT__regbank[0x40U] = 4U;
        vlTOPp->regbank__DOT__regbank[0x41U] = 2U;
        vlTOPp->regbank__DOT__regbank[0x42U] = 0U;
        vlTOPp->regbank__DOT__regbank[0x43U] = 0U;
        vlTOPp->regbank__DOT__regbank[0x44U] = 1U;
        vlTOPp->regbank__DOT__regbank[0x45U] = 0U;
        vlTOPp->regbank__DOT__regbank[0x46U] = 0U;
        vlTOPp->regbank__DOT__regbank[0x47U] = 0U;
        vlTOPp->regbank__DOT__regbank[0x48U] = 0U;
    }
    __Vilp = 0U;
    while ((__Vilp <= 0x48U)) {
        vlTOPp->__Vcellout__regbank__regbank_out[__Vilp] 
            = vlTOPp->regbank__DOT__regbank[__Vilp];
        __Vilp = ((IData)(1U) + __Vilp);
    }
    vlTOPp->__Vcellout__regbank__reg_rdata = ((IData)(vlTOPp->regbank__DOT__a4lsport_read_req)
                                               ? ((0x48U 
                                                   > vlTOPp->regbank__DOT__a4lsport_raddr)
                                                   ? 
                                                  ((0x48U 
                                                    >= 
                                                    (0x7fU 
                                                     & vlTOPp->regbank__DOT__a4lsport_raddr))
                                                    ? 
                                                   vlTOPp->regbank__DOT__regbank
                                                   [
                                                   (0x7fU 
                                                    & vlTOPp->regbank__DOT__a4lsport_raddr)]
                                                    : 0U)
                                                   : 0xdeadbeefU)
                                               : 0U);
    __Vilp = 0U;
    while ((__Vilp <= 0x48U)) {
        VL_ASSIGN_SII(32,vlTOPp->regbank_out[__Vilp], 
                      vlTOPp->__Vcellout__regbank__regbank_out
                      [__Vilp]);
        __Vilp = ((IData)(1U) + __Vilp);
    }
    VL_ASSIGN_SII(32,vlTOPp->reg_rdata, vlTOPp->__Vcellout__regbank__reg_rdata);
}

VL_INLINE_OPT void Vregbank::_combo__TOP__5(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_combo__TOP__5\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    VL_ASSIGN_ISI(32,vlTOPp->__Vcellinp__regbank__reg_araddr, vlTOPp->reg_araddr);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_arvalid, vlTOPp->reg_arvalid);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_rready, vlTOPp->reg_rready);
}

VL_INLINE_OPT void Vregbank::_sequent__TOP__6(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_sequent__TOP__6\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    if (vlTOPp->__Vcellinp__regbank__aresetn) {
        if (((IData)(vlTOPp->__Vcellinp__regbank__reg_awvalid) 
             & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_write_req)))) {
            vlTOPp->regbank__DOT__a4lsport_waddr = 
                (vlTOPp->__Vcellinp__regbank__reg_awaddr 
                 >> 2U);
        } else {
            if (((IData)(vlTOPp->__Vcellout__regbank__reg_bvalid) 
                 & (IData)(vlTOPp->__Vcellinp__regbank__reg_bready))) {
                vlTOPp->regbank__DOT__a4lsport_waddr = 0U;
            }
        }
    } else {
        vlTOPp->regbank__DOT__a4lsport_waddr = 0U;
    }
    if (vlTOPp->__Vcellinp__regbank__aresetn) {
        if (((IData)(vlTOPp->__Vcellinp__regbank__reg_wvalid) 
             & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req)))) {
            vlTOPp->regbank__DOT__a4lsport_wdata = vlTOPp->__Vcellinp__regbank__reg_wdata;
        } else {
            if (((IData)(vlTOPp->__Vcellout__regbank__reg_bvalid) 
                 & (IData)(vlTOPp->__Vcellinp__regbank__reg_bready))) {
                vlTOPp->regbank__DOT__a4lsport_wdata 
                    = vlTOPp->__Vcellinp__regbank__reg_wdata;
            }
        }
    }
    if (vlTOPp->__Vcellinp__regbank__aresetn) {
        if (((IData)(vlTOPp->__Vcellinp__regbank__reg_awvalid) 
             & (IData)(vlTOPp->__Vcellout__regbank__reg_awready))) {
            vlTOPp->regbank__DOT__a4lsport_write_req = 1U;
        } else {
            if (((IData)(vlTOPp->__Vcellout__regbank__reg_bvalid) 
                 & (IData)(vlTOPp->__Vcellinp__regbank__reg_bready))) {
                vlTOPp->regbank__DOT__a4lsport_write_req = 0U;
            }
        }
    } else {
        vlTOPp->regbank__DOT__a4lsport_write_req = 0U;
    }
    if (vlTOPp->__Vcellinp__regbank__aresetn) {
        if (((IData)(vlTOPp->__Vcellinp__regbank__reg_wvalid) 
             & (IData)(vlTOPp->__Vcellout__regbank__reg_wready))) {
            vlTOPp->regbank__DOT__a4lsport_wdata_req = 1U;
        } else {
            if (((IData)(vlTOPp->__Vcellout__regbank__reg_bvalid) 
                 & (IData)(vlTOPp->__Vcellinp__regbank__reg_bready))) {
                vlTOPp->regbank__DOT__a4lsport_wdata_req = 0U;
            }
        }
    } else {
        vlTOPp->regbank__DOT__a4lsport_wdata_req = 0U;
    }
    VL_ASSIGN_SII(1,vlTOPp->reg_awready, (1U & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_write_req))));
    vlTOPp->__Vcellout__regbank__reg_awready = (1U 
                                                & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_write_req)));
    VL_ASSIGN_SII(1,vlTOPp->reg_wready, (1U & (~ (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req))));
    vlTOPp->__Vcellout__regbank__reg_wready = (1U & 
                                               (~ (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req)));
    vlTOPp->__Vcellout__regbank__reg_bvalid = ((IData)(vlTOPp->regbank__DOT__a4lsport_write_req) 
                                               & (IData)(vlTOPp->regbank__DOT__a4lsport_wdata_req));
    VL_ASSIGN_SII(1,vlTOPp->reg_bvalid, vlTOPp->__Vcellout__regbank__reg_bvalid);
}

VL_INLINE_OPT void Vregbank::_combo__TOP__7(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_combo__TOP__7\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    VL_ASSIGN_ISI(32,vlTOPp->__Vcellinp__regbank__reg_awaddr, vlTOPp->reg_awaddr);
    VL_ASSIGN_ISI(32,vlTOPp->__Vcellinp__regbank__reg_wdata, vlTOPp->reg_wdata);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_awvalid, vlTOPp->reg_awvalid);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_wvalid, vlTOPp->reg_wvalid);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__aresetn, vlTOPp->aresetn);
    VL_ASSIGN_ISI(1,vlTOPp->__Vcellinp__regbank__reg_bready, vlTOPp->reg_bready);
}

void Vregbank::_eval(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_eval\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    vlTOPp->_combo__TOP__2(vlSymsp);
    if (((IData)(vlTOPp->__Vcellinp__regbank__aclk) 
         & (~ (IData)(vlTOPp->__Vclklast__TOP____Vcellinp__regbank__aclk)))) {
        vlTOPp->_sequent__TOP__3(vlSymsp);
    }
    if ((((IData)(vlTOPp->__Vcellinp__regbank__aclk) 
          & (~ (IData)(vlTOPp->__Vclklast__TOP____Vcellinp__regbank__aclk))) 
         | ((~ (IData)(vlTOPp->__VinpClk__TOP____Vcellinp__regbank__aresetn)) 
            & (IData)(vlTOPp->__Vclklast__TOP____VinpClk__TOP____Vcellinp__regbank__aresetn)))) {
        vlTOPp->_sequent__TOP__4(vlSymsp);
    }
    vlTOPp->_combo__TOP__5(vlSymsp);
    if (((IData)(vlTOPp->__Vcellinp__regbank__aclk) 
         & (~ (IData)(vlTOPp->__Vclklast__TOP____Vcellinp__regbank__aclk)))) {
        vlTOPp->_sequent__TOP__6(vlSymsp);
    }
    vlTOPp->_combo__TOP__7(vlSymsp);
    // Final
    vlTOPp->__Vclklast__TOP____Vcellinp__regbank__aclk 
        = vlTOPp->__Vcellinp__regbank__aclk;
    vlTOPp->__Vclklast__TOP____VinpClk__TOP____Vcellinp__regbank__aresetn 
        = vlTOPp->__VinpClk__TOP____Vcellinp__regbank__aresetn;
    vlTOPp->__VinpClk__TOP____Vcellinp__regbank__aresetn 
        = vlTOPp->__Vcellinp__regbank__aresetn;
}

void Vregbank::_eval_initial(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_eval_initial\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    vlTOPp->__Vclklast__TOP____Vcellinp__regbank__aclk 
        = vlTOPp->__Vcellinp__regbank__aclk;
    vlTOPp->__Vclklast__TOP____VinpClk__TOP____Vcellinp__regbank__aresetn 
        = vlTOPp->__VinpClk__TOP____Vcellinp__regbank__aresetn;
}

void Vregbank::final() {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::final\n"); );
    // Variables
    Vregbank__Syms* __restrict vlSymsp = this->__VlSymsp;
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
}

void Vregbank::_eval_settle(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_eval_settle\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    vlTOPp->_settle__TOP__1(vlSymsp);
}

VL_INLINE_OPT QData Vregbank::_change_request(Vregbank__Syms* __restrict vlSymsp) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_change_request\n"); );
    Vregbank* __restrict vlTOPp VL_ATTR_UNUSED = vlSymsp->TOPp;
    // Body
    // Change detection
    QData __req = false;  // Logically a bool
    __req |= ((vlTOPp->__Vcellinp__regbank__aresetn ^ vlTOPp->__Vchglast__TOP____Vcellinp__regbank__aresetn));
    VL_DEBUG_IF( if(__req && ((vlTOPp->__Vcellinp__regbank__aresetn ^ vlTOPp->__Vchglast__TOP____Vcellinp__regbank__aresetn))) VL_DBG_MSGF("        CHANGE: regbank.sv:13: __Vcellinp__regbank__aresetn\n"); );
    // Final
    vlTOPp->__Vchglast__TOP____Vcellinp__regbank__aresetn 
        = vlTOPp->__Vcellinp__regbank__aresetn;
    return __req;
}

#ifdef VL_DEBUG
void Vregbank::_eval_debug_assertions() {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_eval_debug_assertions\n"); );
}
#endif  // VL_DEBUG

void Vregbank::_ctor_var_reset() {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vregbank::_ctor_var_reset\n"); );
    // Body
    { int __Vi0=0; for (; __Vi0<73; ++__Vi0) {
            __Vcellout__regbank__regbank_out[__Vi0] = VL_RAND_RESET_I(32);
    }}
    __Vcellinp__regbank__reg_rready = VL_RAND_RESET_I(1);
    __Vcellout__regbank__reg_rvalid = VL_RAND_RESET_I(1);
    __Vcellout__regbank__reg_rdata = VL_RAND_RESET_I(32);
    __Vcellout__regbank__reg_arready = VL_RAND_RESET_I(1);
    __Vcellinp__regbank__reg_arvalid = VL_RAND_RESET_I(1);
    __Vcellinp__regbank__reg_araddr = VL_RAND_RESET_I(32);
    __Vcellinp__regbank__reg_bready = VL_RAND_RESET_I(1);
    __Vcellout__regbank__reg_bvalid = VL_RAND_RESET_I(1);
    __Vcellout__regbank__reg_wready = VL_RAND_RESET_I(1);
    __Vcellinp__regbank__reg_wvalid = VL_RAND_RESET_I(1);
    __Vcellinp__regbank__reg_wdata = VL_RAND_RESET_I(32);
    __Vcellout__regbank__reg_awready = VL_RAND_RESET_I(1);
    __Vcellinp__regbank__reg_awvalid = VL_RAND_RESET_I(1);
    __Vcellinp__regbank__reg_awaddr = VL_RAND_RESET_I(32);
    __Vcellinp__regbank__aresetn = VL_RAND_RESET_I(1);
    __Vcellinp__regbank__aclk = VL_RAND_RESET_I(1);
    { int __Vi0=0; for (; __Vi0<73; ++__Vi0) {
            regbank__DOT__regbank[__Vi0] = VL_RAND_RESET_I(32);
    }}
    regbank__DOT__a4lsport_read_req = VL_RAND_RESET_I(1);
    regbank__DOT__a4lsport_write_req = VL_RAND_RESET_I(1);
    regbank__DOT__a4lsport_wdata_req = VL_RAND_RESET_I(1);
    regbank__DOT__a4lsport_raddr = VL_RAND_RESET_I(32);
    regbank__DOT__a4lsport_wdata = VL_RAND_RESET_I(32);
    regbank__DOT__a4lsport_waddr = VL_RAND_RESET_I(32);
    regbank__DOT____Vlvbound1 = VL_RAND_RESET_I(32);
    __VinpClk__TOP____Vcellinp__regbank__aresetn = VL_RAND_RESET_I(1);
    __Vchglast__TOP____Vcellinp__regbank__aresetn = VL_RAND_RESET_I(1);
}
