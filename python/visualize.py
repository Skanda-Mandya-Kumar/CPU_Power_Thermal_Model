import csv,sys
def render(path):
    with open(path) as f:rows=list(csv.DictReader(f))
    if not rows:raise ValueError("empty telemetry")
    end=float(rows[-1]["time_s"]);w=760;h=180
    print('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="560"><rect width="100%" height="100%" fill="white"/>')
    for i,(key,label,color) in enumerate([("temp_c","Temperature (C)","#b45309"),("total_w","Power (W)","#2563eb"),("frequency_ghz","Frequency (GHz)","#047857")]):
        y=i*h;values=[float(r[key]) for r in rows];lo=min(0,min(values));hi=max(lo+1,max(values));pts=" ".join(f'{50+680*float(r["time_s"])/end},{y+150-110*(v-lo)/(hi-lo)}' for r,v in zip(rows,values))
        print(f'<text x="50" y="{y+20}" font-size="15">{label}</text><text x="5" y="{y+45}" font-size="11">{hi:.1f}</text><path d="M50 {y+40} V{y+150} H730" stroke="gray" fill="none"/><polyline points="{pts}" stroke="{color}" fill="none" stroke-width="2"/>')
    print('</svg>')
if __name__=="__main__":render(sys.argv[1])
