#!/usr/bin/env python3
"""System health monitor: CPU, memory, disk, top processes. Alerts over thresholds."""
import os, shutil, subprocess, sys, time
CPU_LIMIT=float(os.getenv("CPU_LIMIT","80")); MEM_LIMIT=float(os.getenv("MEM_LIMIT","80")); DISK_LIMIT=float(os.getenv("DISK_LIMIT","80"))
def cpu_percent():
    def read():
        v=list(map(int,open("/proc/stat").readline().split()[1:])); return sum(v), v[3]+v[4]
    t1,i1=read(); time.sleep(0.5); t2,i2=read()
    return 100*(1-(i2-i1)/(t2-t1)) if t2>t1 else 0.0
def mem_percent():
    d={}
    for line in open("/proc/meminfo"):
        k,v=line.split(":"); d[k]=int(v.split()[0])
    return 100*(1-d["MemAvailable"]/d["MemTotal"])
def main():
    cpu,mem=cpu_percent(),mem_percent(); disk=shutil.disk_usage("/").used/shutil.disk_usage("/").total*100
    alerts=[]
    for name,val,lim in [("CPU",cpu,CPU_LIMIT),("Memory",mem,MEM_LIMIT),("Disk",disk,DISK_LIMIT)]:
        print(f"{name}: {val:.1f}% (threshold {lim:.0f}%)")
        if val>lim: alerts.append(f"ALERT: {name} usage {val:.1f}% exceeds {lim:.0f}%")
    print("\nTop processes by CPU:")
    ps=subprocess.run(["ps","-eo","pid,comm,%cpu,%mem","--sort=-%cpu"],capture_output=True,text=True).stdout.splitlines()
    for line in ps[:6]: print(line)
    for a in alerts: print(a)
    if alerts:
        with open("health_alerts.log","a") as f: f.write("\n".join(alerts)+"\n")
    return 1 if alerts else 0
if __name__=="__main__": sys.exit(main())
