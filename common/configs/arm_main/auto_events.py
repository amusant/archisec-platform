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
        self.t = multiprocessing.Process(target=self.__loop__,)
        self._signal_flag=multiprocessing.Event()
        self.t.start()
        self.schedule()
    def __loop__(self,):
        while True:
            if self._signal_flag.wait(10):
                self._signal_flag.clear()
                asyncio.run(self.__wait__())

    def schedule(self):
        self.eventq.schedule(self,m5.curTick()+1)
    async def __wait__ (self):
        await asyncio.sleep(20)
        self.__main__()
        self.schedule()
    def __call__(self):
        print("event call")
        self._signal_flag.set()
    def __main__(self):
        print(colored(f"M5OUT:{m5.options.outdir}",'red'))
        print(colored(f"family:{self.args.soc_family} config:{self.args.soc_config}",'red'))
    def close(self):
        print("closing")
        if not hasattr(self,"t"):
            return
        if self.t is  None:
            return
        if self.t.is_alive():
            print(colored(f"Quitting advertising",'red'))
            self.t.terminate()
            self.t.kill()
            self.t.join()
            self.t.close()
            self.t=None
    def __del__(self):
        self.close()
                

class WhileRunningEvents():
    def __init__(self, root,args):
        self.root=root
        self.args=args
        self.advert=RegularAdvertising(root,args)
        root.system.auto_gdb()
    def __enter__(self):
        return self
    def __exit__(self,type, value, traceback):
        self.advert.close()
        self.root.system.clean_gdb()
        return True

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