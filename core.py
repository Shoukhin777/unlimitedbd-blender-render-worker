# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
from pathlib import Path
import subprocess,tempfile,sys
def run(d):
    if set(d)!={"start","end","width","height"}:raise ValueError("unknown fields")
    a=num(d["start"],1,1000000);b=num(d["end"],a,min(a+11,1000000));w=num(d["width"],64,512);h=num(d["height"],64,512)
    return {"start":a,"end":b,"width":w,"height":h,"frames":b-a+1,"device":"CPU","samples":1,"threads":2}
def execute(d,blender,scene,output):
    plan=run(d);exe=Path(blender).resolve(strict=True);src=Path(scene).resolve(strict=True);out=Path(output).resolve()
    if not exe.is_file() or exe.name.lower() not in ("blender","blender.exe") or not src.is_file() or src.suffix.lower()!=".blend":raise ValueError("trusted executable and blend file required")
    out.mkdir(exist_ok=False)
    with tempfile.TemporaryDirectory(prefix="blender-job-") as td:
        config=Path(td)/"job.json";config.write_text(json.dumps(plan),encoding="utf-8")
        worker=Path(__file__).with_name("blender_worker.py").resolve()
        subprocess.run([str(exe),"--background","--factory-startup","--disable-autoexec",str(src),"--python-exit-code","1","--python",str(worker),"--",str(config),str(out)],check=True,timeout=120,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    expected=[out/("frame-%06d.png"%i) for i in range(plan["start"],plan["end"]+1)]
    if any(not p.is_file() or p.stat().st_size<24 for p in expected):raise ValueError("incomplete output")
    return {"completed_frames":len(expected),"frames":[p.name for p in expected]}
