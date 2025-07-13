from tee_time.scripts.attack_monitor import AttackMonitorBase
from tee_time.scripts.vscan import VictimScanBase,TeeTimeIniFile
from tee_time.scripts.m5env import M5envScriptHandler
from tee_time.vs_lib.kep_base_toolbox import PRINT
import importlib
import sys
import traceback
from gdb_tools.gdb_config import RESETABLE_GDB_GEM5,SimpleCommand
import gdb
from tee_time.tt_gem5 import TEETimeGem5Interface,TTGem5_ScriptHandler

global tee_time_conf,vbase,scenario_counter
vbase=None
tee_time_conf=None

class Gem5ScenarioAPI():
    def __init__(self,tmp_handler:TTGem5_ScriptHandler,reset_count):
        self._reset_count=reset_count
        self._handler=tmp_handler
    def run_next(self,msg):
        if self._handler.GEM5_EXIT_ENABLED():
            self._handler.tee_time_next(msg)
    def get_restart_counter(self):
        return self._reset_count
    def run_restart(self,msg,from_cpt):
        self._handler._next_scenario=self.curr_scenario()
        self._handler.GEM5().restart_gem5(msg,delayed=True,from_cpt=from_cpt)
    def set_next_scenario(self,scen_name):
        self._handler._next_scenario=scen_name
    def curr_scenario(self):
        return self._handler._tmphandlername
    def get_gem5_info(self,path):
        #path can not include comma
        return gdb.execute(f"monitor exec:print(str({path}))",to_string=True)

TEE_TIME_SCENARIOS={
    "attack_monitor":AttackMonitorBase,
    "victim_scan":VictimScanBase,
    "vscan":VictimScanBase,
    "m5env":M5envScriptHandler,
}
def tt_main_f(tee_time_scenarios_dict=TEE_TIME_SCENARIOS,tt_gem5_intf_type=TEETimeGem5Interface):
    def main_f(reset_count,):
        global vbase,tee_time_conf,scenario_counter
        next_scenario_name=None
        if tee_time_conf is None:
            print("importing TEE-TIME conf")
            with TeeTimeIniFile("gdb.ini") as INI:
                tee_time_conf=INI["general"]["TEE_TIME"]
        if (reset_count>0):
            print("cleaning last scenario handler")
            next_scenario_name=vbase.get_next_scenario(scenario_counter)
            try:
                vbase.clean()
                vbase.__del__()
            except BaseException as e:
                traceback.print_exc(file=sys.stdout)
                raise e
        else:
            scenario_counter=0
            SimpleCommand("tt_next",lambda args:vbase.tee_time_next(args))
            SimpleCommand("tt_pyend",lambda args:vbase.scenario_end())
            SimpleCommand("tt_pyend_reload",lambda args:vbase.scenario_end(True))
            scenario_list=tee_time_conf.split(",")
            if scenario_counter>=len(scenario_list):
                #do nothing
                if vbase is not None:
                    vbase.GEM5().gdb_gem5_interrupt()
                return 

            #determining first scenario
            next_scenario_name=scenario_list[scenario_counter]
        next_hander_name=next_scenario_name
        with TeeTimeIniFile("gdb.ini") as INI:  
            name=INI.scenario_from_ini(next_scenario_name)
            if name!=None:
                print(f"found TT_SCENARIO:{name} for {next_scenario_name}")
                next_hander_name=name
        next_hander=tee_time_scenarios_dict[next_hander_name]


        #temporary derived handler adding TEE-time function replacement
        class _TMPHandler(next_hander):
            def __init__(self,name):
                global scenario_counter
                self._tmphandlername=name
                with TeeTimeIniFile("gdb.ini") as INI:
                    self.tt_scenario_list=INI["general"]["TEE_TIME"].split(",")
                self._next_scenario=None
                self._next_scenario_cnt=scenario_counter+1
                if self._next_scenario_cnt<len(self.tt_scenario_list):
                    self._next_scenario=self.tt_scenario_list[scenario_counter+1]
                super().__init__(scenario_name=name,tt_gem5_intf=tt_gem5_intf_type())
            def tee_time_next(self,msg=""):
                global scenario_counter
                scenario_counter=scenario_counter+1
                self.GEM5().restart_gem5(msg)#Exit gem5 by restarting it
            def scenario_end(self,reload=False):
                end_python=None
                with TeeTimeIniFile("gdb.ini") as INI:
                    end_python=INI["general"]["tt_auto_python_script"]
                if end_python is None or end_python=="":
                    self.tee_time_next()
                try:
                    sys.path.append(".")
                    mod=importlib.import_module(end_python.replace(".py",""))
                    if reload:
                        importlib.reload(mod)
                    mod.__main__(Gem5ScenarioAPI(self,reset_count))
                except:
                    traceback.print_exc(file=sys.stdout)
            def SCENARIO_END(self):
                self.scenario_end()
                return
            def GEM5_EXIT(self):
                self.scenario_end()
                self.tee_time_next()
            def GEM5_EXIT_ENABLED(self):
                #proceed to next step if it exists
                #do no restart if they are no more scenario to run
                return self._next_scenario!=None
            def get_next_scenario(self,cnt=None):
                if cnt==None:
                    return self._next_scenario
                else:
                    if cnt<self._next_scenario_cnt:
                        return self._tmphandlername
                    else:
                        return self._next_scenario

        #lets go from here
        PRINT(f"Running[{scenario_counter}]: {next_scenario_name}, reset={reset_count}")
        vbase=_TMPHandler(next_scenario_name)
        if reset_count>0:#following reset automatically continue the execution
            vbase.GEM5().gdb_gem5_continue()
    return main_f
if __name__ == "__main__":
    RESETABLE_GDB_GEM5(tt_main_f(TEE_TIME_SCENARIOS,tt_gem5_intf_type=TEETimeGem5Interface))