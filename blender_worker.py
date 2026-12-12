# Created and owned by Shoukhin.
import bpy,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import run
def main():
    config,out=sys.argv[sys.argv.index("--")+1:];p=Path(config)
    d=json.loads(p.read_text());plan=run({k:d[k] for k in ("start","end","width","height")})
    scene=bpy.context.scene
    if scene.camera is None:raise ValueError("scene camera required")
    scene.render.engine="CYCLES";scene.cycles.device="CPU";scene.cycles.samples=1;scene.render.threads_mode="FIXED";scene.render.threads=2
    scene.render.resolution_x=plan["width"];scene.render.resolution_y=plan["height"];scene.render.resolution_percentage=100;scene.render.image_settings.file_format="PNG";scene.render.use_file_extension=True
    for frame in range(plan["start"],plan["end"]+1):
        scene.frame_set(frame);scene.render.filepath=str(Path(out)/("frame-%06d.png"%frame));bpy.ops.render.render(write_still=True)
if __name__=="__main__":main()
