import glob,time,csv,sys
from pathlib import Path
def read(path):
    try:return int(Path(path).read_text().strip())
    except (OSError,ValueError):return None
def collect(seconds=10):
    paths=sorted(set(glob.glob("/sys/class/thermal/thermal_zone*/temp")+glob.glob("/sys/class/powercap/*/energy_uj")+glob.glob("/sys/class/powercap/*/*/energy_uj")+glob.glob("/sys/devices/system/cpu/cpu*/cpufreq/scaling_cur_freq")))
    if not paths:raise SystemExit("No supported Linux telemetry paths")
    w=csv.writer(sys.stdout);w.writerow(["elapsed_s","path","raw_value","unit"]);start=time.monotonic()
    while time.monotonic()-start<seconds:
        for p in paths:
            v=read(p)
            if v is not None:w.writerow([time.monotonic()-start,p,v,"mC" if p.endswith("/temp") else "uJ" if p.endswith("energy_uj") else "kHz"])
        time.sleep(1)
if __name__=="__main__":collect(float(sys.argv[1]) if len(sys.argv)>1 else 10)
