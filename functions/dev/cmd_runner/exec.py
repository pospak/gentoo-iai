import subprocess as sb

class Run:
    def __init__(self):
        self.debug = True
    def cmd(self,command,**kwargs):
        if self.debug:
            print(f"[DRY-RUN] {' '.join(command)}")
        else:
            sb.run(command,**kwargs)
                    
