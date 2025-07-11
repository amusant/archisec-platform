from gdb_gem5_tools.gdb_config import RESETABLE_GDB_GEM5
from common.tee_time.tee_time import tt_main_f,TEETimeGem5Interface,TEE_TIME_SCENARIOS

class MyTEETimeGem5Interface(TEETimeGem5Interface):
    def thread_to_cluster_cpu(self, thread):
        return 0,thread

if __name__ == "__main__":
    RESETABLE_GDB_GEM5(tt_main_f(TEE_TIME_SCENARIOS,tt_gem5_intf_type=MyTEETimeGem5Interface))