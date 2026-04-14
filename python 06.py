import psutil#python system utils

print("=== System Health Check ===\n")

cpu=psutil.cpu_percent(interval=1)
mem=psutil.virtual_memory()

print(f"CPU Usage    :{cpu}%")
print(f"Memory Usage :{mem.percent}%")
print(f"Used Memory  :{mem.used /(1024**3):.1f} GB")

if cpu > 80 or mem.percent>85:
    print("ALERT:High usage! server may become slow!")
else:
    print("ALL good!")
