import psutil
import time
from datetime import datetime

def abnormalusage():
    cputlimit=25
    ramlimitmb=500
    print("\nHigh Resource Processes:\n")
    for p in psutil.process_iter(['pid','name']):
        try:
            if p.name().lower() == "system idle process":
                continue
            cpu=p.cpu_percent()
            mem=p.memory_info().rss/(1024*1024)

            if cpu > cpulimit or mem >ramlimittmb:
                print(f"{p.name()} | CPU {cpu}% |RAM {int(mem)} MB")
        except:
            pass
abnormalusage()
