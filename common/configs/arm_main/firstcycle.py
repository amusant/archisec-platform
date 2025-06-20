import m5
import os
import shutil
import subprocess

class FirstCycleEvent(m5.event.Event):
    def __init__(self, root,args):
        super().__init__()
        self.root=root
        self.args=args
        self.priority=m5.event.Event.Maximum_Pri
        self.eventq = m5.event.getEventQueue(0)
        self.eventq.schedule(self, 0)
    def __call__(self):
        print("FIRST CYCLE")
        print("lauching SCREEN")
        #screen_name="GDB--"+m5.options.outdir
        #proc = subprocess.Popen(f'screen -S {screen_name}', shell=True, stdout=subprocess.PIPE, stdin=subprocess.PIPE)
        #proc.stdin.write('echo I would like to be inside screen here.\n')