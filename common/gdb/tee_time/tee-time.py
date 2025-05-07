from tee_time.attack_monitor import AttackMonitorBase
from tee_time.vscan import VictimScanBase,TeeTimeIniFile
from tee_time.vs_lib.kep_base_toolbox import PRINT
from gdb_config import INIT_GDB_GEM5,GET_M5OUT_DIR,GET_CONNECT_TIME,RESETABLE_GDB_GEM5,RESTART_GEM5,GDB_GEM5_CONTINUE,GDB_GEM5_INTERRUPT
import gdb
TEE_TIME_SCENARIOS={
    "attack_monitor":AttackMonitorBase,
    "victim_scan":VictimScanBase,
    "vscan":VictimScanBase,
}


global tee_time_conf,vbase,scenario_counter
vbase=None
tee_time_conf=None
def tee_time_next():
    global scenario_counter
    scenario_counter=scenario_counter+1
    RESTART_GEM5()#Exit gem5 by restarting it
class TeeTimeNextStep(gdb.Command):
        def __init__ (self,):
            super (TeeTimeNextStep, self).__init__ ("tt_next",gdb.COMMAND_USER)
        def invoke (self, arg, from_tty):
            tee_time_next()
def main_f(reset_count):
    global vbase,tee_time_conf,scenario_counter

    if tee_time_conf is None:
        print("importing TEE-TIME conf")
        with TeeTimeIniFile("gdb.ini") as INI:
            tee_time_conf=INI["general"]["TEE_TIME"]
    if (reset_count>0):
        print("cleaning last scenario handler")
        vbase.clean()
        vbase.__del__()
    else:
        scenario_counter=0
        TeeTimeNextStep()
    scenario_list=tee_time_conf.split(",")
    if scenario_counter>=len(scenario_list):
        #do nothing
        GDB_GEM5_INTERRUPT()
        return 

    #determining next scenario
    next_scenario=scenario_list[scenario_counter]
    next_hander=TEE_TIME_SCENARIOS[next_scenario]


    
    class _TMPHandler(next_hander):
        def GEM5_EXIT(self):
            tee_time_next()
        def GEM5_EXIT_ENABLED(self):
            global scenario_counter
            #proceed to next step if it exists
            #do no reset if they are no more scenario to run
            return (scenario_counter+1)<len(scenario_list)

    #lets go from here
    PRINT(f"Running[{scenario_counter}]: {next_scenario}, reset={reset_count}")
    vbase=_TMPHandler()
    if reset_count>0:#following reset automatically continue the execution
        GDB_GEM5_CONTINUE()
    
if __name__ == "__main__":
    RESETABLE_GDB_GEM5(main_f)