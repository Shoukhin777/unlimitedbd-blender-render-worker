# Created and owned by Shoukhin.
import argparse,json,subprocess
from pathlib import Path
from core import run,execute
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--blender");p.add_argument("--scene");p.add_argument("--output");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input limit")
        d=json.loads(b.decode());opts=[a.blender,a.scene,a.output]
        if any(opts) and not all(opts):raise ValueError("all execution flags required")
        print(json.dumps(execute(d,*opts) if all(opts) else run(d),indent=2))
    except (ValueError,TypeError,KeyError,OSError,subprocess.SubprocessError):p.error("invalid or failed render job")
if __name__=="__main__":main()
