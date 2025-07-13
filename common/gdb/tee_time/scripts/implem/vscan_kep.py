#This file have to be imported inside gdb 
import gdb
import common.gdb_mem as gdb_mem
from common.random_bp import StepBp
from common.binary_inv import *
from tee_time.vs_lib import *

from .base.kep import KEP_ScriptBp
class KEP_VictimScanBp(KEP_ScriptBp):
        _SegmentControl={}
        def __init__ (self,kep:KEP,elfi,vs_handler,*args,**kwargs):
            super().__init__(kep,elfi,vs_handler,*args,**kwargs)
            #for z in KEP.zoneList():
            #    #zone don't conflict with other label
            #    scan.add_kep_state_list(self.name(),state_list,ignore_conflict=True)
        def vs_handler(self)->CacheTracker:
            return self.handler
        def caches_flush(self):
            return self.vs_handler().caches_flush()
        def l1_flush(self):
            self.vs_handler().l1_flush()
        def l2_flush(self):
            self.vs_handler().l2_flush()
        
        def stop_message(self,tic,keyword="KEP"):
            curr_pos=f"{self.currExecPos()} [{tic}]"
            self.handler.vs_print(f">>>{keyword}:{self.kep.getTypeName()}:{self.name()}@{curr_pos}")
            self.handler.vs_print(f"\tnames:{self.kep.getNames()}")
        def resume_message(self):
            print(">>>>",self.kep.getTypeName(),self.name(),"Resuming Execution @",self.currExecPos())

        def delay_stop(self):
            self.changeBin()
            tic=self.getTick()
            self.stop_message(tic,"DelayKEP")
            if self.kep.isRestricted():
                self.vs_handler().dump_diff(self.kep)
                if not self.kep.hasNoflush():
                    self.caches_flush()
            elif self.kep.isDelayed():
                self.vs_handler().dump(self.kep)
                if not self.kep.hasNoflush():
                    self.caches_flush()
            elif self.kep.isScoped() or self.kep.isScopedTracker():
                #self.dump()
                #self.caches_flush()
                print("scope created")
                if not self.vs_handler().isTracking():
                    self.vs_handler().startTracking(self.kep)
                self.scope_create()

            self.resume_message()
            self.delay_bp.enabled=False
            return BP_CONTINUE
            pass
        def scope_stop(self):
            self.changeBin()
            tic=self.getTick()
            self.stop_message(tic,"ScopeKEP")
            if self.kep.isScoped():
                self.vs_handler().dump(self.kep)
                if not self.kep.hasNoflush():
                    self.caches_flush()
                self.resume_message()
                return BP_CONTINUE
            elif self.kep.isScopedTracker():
                self.vs_handler().finishTracking(self.kep)
                #self.dump_none()
                if not self.kep.hasNoflush():
                    self.caches_flush()
                self.resume_message()
                return BP_CONTINUE 
            else:
                return BP_STOP
        def bp_stop(self):
            self.changeBin()
            tic=self.getTick()
            if self.getLength()>0:
                if hasattr(self,'last_tick'):
                    if (tic-self.last_tick) <self.getLength():
                        print("double trigger")
                        return BP_STOP
            self.stop_message(tic)
            if self.kep.isPonctualFlush() or self.kep.isPonctual():
                if self.name()=="None":
                    #if None classical dump
                    self.vs_handler().dump(self.kep)
                    if self.kep.isPonctualFlush():
                        if not self.kep.hasNoflush():
                            self.caches_flush()
                else:
                    self.vs_handler().dump(self.kep)
                    if self.kep.isPonctualFlush():
                        if not self.kep.hasNoflush():
                            self.caches_flush()
            elif self.kep.isFlush():
                self.caches_flush()
            elif self.kep.isRestricted():
                self.vs_handler().pre_dump(self.kep)
                self.delay_create()
            elif self.kep.isDelayed():
                self.delay_create()
            elif self.kep.isScoped():
                #self.dump_none()F
                #self.caches_flush()
                self.delay_create()
            elif self.kep.isScopedTracker():
                #self.dump_none()
                #Don't delete (this is needed to have cache content updated)
                if not self.kep.hasNoflush():
                    self.caches_flush()#needed
                if not self.vs_handler().isTracking():
                    self.vs_handler().startTracking(self.kep)
                self.delay_create()
            elif self.kep.isTrackerEntry():
                #if not self.isTracking():
                #    self.dump_none()
                #Don't delete (this is needed to have cache content updated)
                if not self.kep.hasNoflush():
                    self.caches_flush()#needed
                self.vs_handler().startTracking(self.kep)
            elif self.kep.isTrackerExit():
                self.vs_handler().finishTracking(self.kep)
                #self.dump_none()
                if not self.kep.hasNoflush():
                    self.caches_flush()
            elif self.kep.isTrackerRotate():
                self.vs_handler().finishTracking(self.kep)
                if not self.kep.hasNoflush():
                    self.caches_flush()#needed
                self.vs_handler().startTracking(self.kep,True)
            elif self.kep.isTrackerCancel():
                self.vs_handler().finishTracking(self.kep,cancel=True)
                #self.dump_none()
                if not self.kep.hasNoflush():
                    self.caches_flush()
            elif self.kep.isTrackerUnknown():
                if not self.kep.hasNoflush():
                    self.caches_flush()#needed
                self.vs_handler().startTracking(self.kep,True)
            elif self.kep.isTrackerRelabel():
                self.vs_handler().trackerRename(self.kep)
            elif self.kep.isDebug():
                pass
            elif self.kep.isTrackerAddLabel():
                self.vs_handler().trackerAddName(self.kep)
            elif self.kep.isSampleZoneEntry():
                self.vs_handler().startSample(self.kep,self.kep.getTimeLength(),
                                              self)
            elif self.kep.isSampleZoneExit():
                self.vs_handler().finishSample(self.kep,self)
            elif self.kep.isZone():
                self.kep.triggerZone()
            else:
                pass
            gdb_mem.add_current_frame()
            if not self.vs_handler().disable_on_fly_report:
                self.report_state()
            if self.getLength()>0:
                self.last_tick=tic
            self.resume_message()
            if self.kep.isDebug() or self.kep.hasDebug():
                return BP_STOP
            else:
                return BP_CONTINUE
        def gen_step(self):
            self.step = self.getKEP()
        def schedule_next(self):
            self.gen_step()
            self.enabled=True
        def step_stop(self):
            self.changeBin()
            if self.kep.isSampleZoneEntry():
                #produced by Zone Entry
                #rescheduling breakpoint
                self.step_bp.enabled=True
                if self.kep.hasKEP():
                    self.vs_handler().dump(self.kep)
                if self.kep.hasFlush():
                    self.caches_flush()
            else:
                self.step_bp.enabled=False
                print("Not implemented")
            return BP_CONTINUE
        def message_stop(self):
            msg=self.kep.trigger_msg(self.getTick())
            self.handler.vs_print(msg)
            return BP_CONTINUE
        def report_state(self):
            self.vs_handler().SCAN().print_top_score(3)
            #self.async_state_report()

        def async_state_report(self):
            with open("report.curr.ignore","w") as f:
                f.write(self.vs_handler().SCAN().export_info(0,0,0))

