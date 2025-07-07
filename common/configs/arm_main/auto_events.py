import m5
import os
import shutil
import subprocess
import asyncio
from termcolor import colored, cprint
import multiprocessing
class RegularAdvertising(m5.event.Event):
    def __init__(self, root,args):
        super().__init__()
        self.root=root
        self.args=args
        self.priority=m5.event.Event.Maximum_Pri
        self.eventq = m5.event.getEventQueue(0)
        self.schedule()
    def __loop__(self,):
        while True:
            asyncio.run(self.__wait__())
    def schedule(self):
        self.eventq.schedule(self,m5.curTick())
    async def __wait__ (self):
        await asyncio.sleep(20)
        self.__main__()
        #self.schedule()
    def __call__(self):
        self.t = multiprocessing.Process(target=self.__loop__,)
        self.t.start()
    def __main__(self):
        print(colored(f"M5OUT:{m5.options.outdir}",'red'))
    def __del__(self):
        if hasattr(self,"t"):
            if self.t.is_alive():
                print(colored(f"Quitting advertising",'red'))
                self.t.terminate()


class FirstCycleEvent(m5.event.Event):
    def __init__(self, root,args):
        super().__init__()
        self.root=root
        self.args=args
        self.priority=m5.event.Event.Maximum_Pri
        self.eventq = m5.event.getEventQueue(0)
        self.eventq.schedule(self, m5.curTick())
    def __call__(self):
        print("FIRST CYCLE")
        print("lauching SCREEN")
        #screen_name="GDB--"+m5.options.outdir
        #proc = subprocess.Popen(f'screen -S {screen_name}', shell=True, stdout=subprocess.PIPE, stdin=subprocess.PIPE)
        #proc.stdin.write('echo I would like to be inside screen here.\n')