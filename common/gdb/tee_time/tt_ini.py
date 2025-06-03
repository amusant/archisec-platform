from tee_time.vs_lib import IniFile
import os
class TeeTimeIniFile(IniFile):
    def __init__(self,file):
        super(TeeTimeIniFile,self).__init__(file)
        #adding all entries
        
        self.add_completing_prop("m5env","disable_attack",None,"disabling attack?[true/false]").default_complete("python")

        self.add_completing_prop("m5env","attack_args","","attack args").default_complete("python")
        
        self["general"]("M5_EXIT").flag(True,default_complete=True)
        self["general"]("FAST").flag(True,default_complete=True)
        self["general"]("TEE_TIME").string("vscan,attack_monitor",default_complete=True)
        self["general"]("tt_auto_python_script").string("",default_complete=True)
        
        self.add_completing_prop("general","label","label.csv","path is relative to m5out subfolders",
                   check_lambda=lambda x:os.path.exists(x)).default_complete("python")
        self.add_completing_prop("general","VICTIM_ELF",'',"victim binary file",
                   check_lambda=lambda x:os.path.exists(x)).default_complete("python")
        self.add_completing_prop("general","VICTIM_TYPE","ta","victim type",
                   check_lambda=lambda x: x in ["ta","elf","linux"]).default_complete("python")
        self["general"]("VICTIM_FS_NAME").string("attack",default_complete=True)
        self.add_completing_prop("general","ATTACK_ELF",'',"attacl binary file",
                   check_lambda=lambda x:os.path.exists(x)).default_complete("python")
        self["general"]("ATTACK_FS_NAME").string("attack",default_complete=True)
        
        self.add_completing_prop("general","ATTACK_TYPE","ta","attack elf type",
                   check_lambda=lambda x: x in ["ta","elf","linux"]).default_complete("python")
        self["general"]("ATTACK_ELF_OFFSET").hex(0x0,default_complete=True)
        self.add_completing_prop("general","attack_thread","5","attack current thread",
                   ).default_complete("python")
        
        self("m5env").__dict__()
         
        
        #victim_scan
        #self.add_completing_prop("victim_scan","NONE_RAND_MIN",'80000',"rand max [int]",
        #      check_lambda=lambda x: x.isnumeric(),translate_lambda=lambda x:x).default_complete()             
        #self.add_completing_prop("victim_scan","NONE_RAND_MAX",'800000',"rand min [int]",
        #       check_lambda=lambda x: x.isnumeric()and int(x)>=int(self["victim_scan"]["NONE_RAND_MIN"]),translate_lambda=lambda x:x
        #       ).default_complete() 
        self["victim_scan"]("TT_SCENARIO").string("victim_scan",default_complete=True)
        self["victim_scan"]("TRACKER_MODE").string("1_hit",default_complete=True)
        self["victim_scan"]("TRACKER_ADD_ORIGIN").flag(True,default_complete=True)
        self["victim_scan"]("L2_FLUSH").flag(True,default_complete=True)
        self["victim_scan"]("L2_FLUSH").flag(True,default_complete=True)
        self["victim_scan"]("flush_victim").flag(False,default_complete=True)
        self["victim_scan"]("DROP_UNSECURE").flag(True,default_complete=True)
        self["victim_scan"]("on_fly_report").flag(True,default_complete=True)
        self["victim_scan"]("SCORE_NONE").string("1.0",default_complete=True)
        self["victim_scan"]("SCORE_KEP").string("1.0",default_complete=True)
        self["victim_scan"]("SCORE_CONFLICT").string("1.0",default_complete=True)
        self["victim_scan"]("REPORT_NOISE_SETS").int(0,default_complete=True)
        self("victim_scan.m5env").__dict__()
        self["victim_scan.m5env"]("disable_attack").flag(True,default_complete=True)
        
        #fixing old file with attack
        if self["attack"]is not None and self["attack_monitor"] is None:
            self["attack_monitor"]=self["attack"]
        
        #attack monitor
        self("attack_monitor.m5env").__dict__()
        self["attack_monitor"]("TT_SCENARIO").string("attack_monitor",default_complete=True)
        self["attack_monitor"]("AUTO_LABELS").flag(False,default_complete=True)
        self["attack_monitor"]("AUTO_VICTIMS").flag(True,default_complete=True)
        self["attack_monitor"]("DETECTABLE_STATES").string("",default_complete=True)
        self["attack_monitor"]("WAIT_AT_ATTACK_END").flag(True,default_complete=True)
        self["attack_monitor"]("WAIT_AT_ATTACK_START").flag(False,default_complete=True)
        self["attack_monitor"]("CPT_AT_ATTACK_START").flag(False,default_complete=True)
        self["attack_monitor"]("HIGH_PRECISION_SIMU_BEFORE_ROI").flag(True,default_complete=True)
        self["attack_monitor"]("attack_start").string("")
        self["attack_monitor"]("attack_end").string("")
        self["attack_monitor"]("attack_on_the_fly").string("")
        self["attack_monitor"]("on_the_fly_actions").string("")
        self["attack_monitor"]("extract").string("",default_complete=True)
        self["attack_monitor"]("IRQ_HANDLER_ADDRESSES").string("",default_complete=True)
        self["attack_monitor"]("IRQ_DEBUG").flag(False,default_complete=True)
        self["attack_monitor"]("ADD_WORRY_PRIME").flag(True,default_complete=True)
        self["attack_monitor"]("ADD_REVERSE").flag(True,default_complete=True)
        self["attack_monitor"]("1KDS_NO_REVERSE").flag(False,default_complete=True)
        #adding entries to real file
        self.save(file,force=True)
    def scenario_from_ini(self,scen_name):
        if scen_name in self.prop_map:
            return self[scen_name]["TT_SCENARIO"]
        return None
    def scenario_m5env_ini(self,scen_name):
        scen_name_m5env=scen_name+".m5env"
        if scen_name_m5env in self.prop_map:
            return self[scen_name_m5env].__dict__()
        return {}