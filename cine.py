"""Entrada común del Estudio Audiovisual. Ejecutar desde la raíz."""
import argparse
import json
import os
import shutil
import subprocess as sp
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

import plugins
from plugins import ROOT, PY
FORMA = ROOT / ".agents/skills/motion-graphics-3d"


def run(*args):
    sp.run(args, check=True)


def listado():
    for name, spec in plugins.CAT.items():
        print(f"{name:16} {'local' if plugins.ready(name) else 'bajo demanda':16} {spec['uso']}")


def doctor():
    checks = {
        "forma":["forma","plan",FORMA/"references/pc.json"],
        "opencv":["opencv","-c","import cv2;print(cv2.__version__)"],
        "canvas":["canvas","-e","require('@napi-rs/canvas').createCanvas(2,2)"],
        "hyperframes":["hyperframes","--version"],
        "reanimate":["reanimate","compare","--help"],
        "ffmpeg":["ffmpeg","-version"],
        "remotion":["remotion","versions"],
        "motion-canvas":["motion-canvas","check"],
        "flow":["flow","probar"],
    }
    errors = 0
    for name,cmd in checks.items():
        if not plugins.ready(name):
            print("Bajo demanda", name)
            continue
        cmds = [cmd]
        if name=="forma":
            cmds.append(["python","-c","import bpy,PIL"])
        if name=="ffmpeg":
            cmds.append(["ffprobe","-version"])
        for args in cmds:
            try:
                sp.check_output([sys.executable,__file__,*args],stderr=sp.STDOUT,timeout=90,
                                env=dict(os.environ,CINE_OFFLINE="1"))
            except (OSError,sp.SubprocessError) as exc:
                print("ERROR",name,exc,getattr(exc,"output",b"")[-600:])
                errors += 1
                break
        else:
            print("OK",name,flush=True)
    return int(bool(errors))


def nuevo(nombre):
    if not nombre or not nombre.isidentifier() or nombre.startswith("_"):
        raise ValueError("Usa un nombre que empiece por letra, sin espacios. Ejemplo: Producto_01")
    folder = ROOT / "Proyectos" / nombre
    folder.mkdir(parents=True, exist_ok=False)
    for sub in ["Referencias", "3D", "Graficos", "Audio", "Montaje", "Exportaciones"]:
        (folder / sub).mkdir()
    shutil.copyfile(FORMA / "references/pc.json", folder / "3D/ejemplo-pc.json")
    (folder / "Brief.md").write_text("# " + nombre + "\n\n## Objetivo y público\n\n## Duración, formato y fps\n\n## Guion por planos\n\n## Recursos y permisos\n\n## Entregables\n", encoding="utf8")
    print(folder)


def galeria():
    cards = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d.lower() not in
                         {"frames","node_modules","__pycache__","lib","motion-graphics-3d","referencias"})
        for name in sorted(files):
            if not name.lower().endswith(".mp4") or (name.startswith("part") and name[4:-4].isdigit()):
                continue
            path = Path(base) / name
            rel = path.relative_to(ROOT)
            group = "3D" if rel.parts[:2] == ("Proyectos","Estudio 3D") else ("Motion" if rel.parts[0]=="videos_completados" else "Cine")
            data = json.loads(sp.check_output([plugins.media("ffprobe"),"-v","error","-select_streams","v:0",
                "-show_entries","stream=width,height:format=duration","-of","json",path]))
            if not data["streams"]:
                continue
            s = data["streams"][0]
            secs = float(data["format"].get("duration",0))
            url = quote(rel.as_posix())
            title = escape(path.stem)
            folder = escape(rel.parent.as_posix() if len(rel.parts)>1 else "Estudio Audiovisual")
            cards.append(f"""<article data-group="{group}"><video controls playsinline preload="metadata"
            src="{url}#t={min(secs*.3,3):.2f}"></video><small>{group} · {s['width']} × {s['height']} · {secs:.1f} s</small>
            <h2><a href="{url}">{title}</a></h2><div>{folder}</div></article>""")
    html = """<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Estudio Audiovisual · Proyectos</title>
<style>
*{box-sizing:border-box}body{background:#141517;color:#f5f2e9;font:16px system-ui;margin:5vw}
header{border-top:2px solid #edb65b;padding-top:18px}h1{font-size:clamp(38px,6vw,84px);letter-spacing:-.055em;margin:16px 0 26px}
small{color:#edb65b;letter-spacing:.08em;text-transform:uppercase;font:13px monospace}
nav{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:36px}
button,input{padding:10px 18px;border:1px solid #545457;border-radius:24px;background:none;color:inherit;font:inherit}
button{cursor:pointer}button[aria-pressed=true]{color:#151515;background:#edb65b;border-color:#edb65b}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:36px 24px}
video{width:100%;aspect-ratio:16/10;background:#080809;display:block;margin-bottom:14px;border-radius:8px}
h2{margin:5px 0;letter-spacing:-.03em}a{color:inherit;text-decoration:none}a:hover{text-decoration:underline}
article div{color:#ababaf;font-size:14px;overflow-wrap:anywhere}
</style><header><small>Archivo local &nbsp; / &nbsp; <span id="count"></span></small><h1>Estudio Audiovisual</h1>
<nav><button aria-pressed="true">Todos</button><button>Cine</button><button>3D</button><button>Motion</button>
<input type="search" placeholder="Buscar por nombre o carpeta" aria-label="Buscar"></nav></header><main>""" + "".join(cards) + """</main>
<script>
let group='Todos';const q=document.querySelector('input');
function filter(){let n=0;for(const card of document.querySelectorAll('article')){
card.hidden=(group!='Todos'&&card.dataset.group!=group)||!card.textContent.toLowerCase().includes(q.value.toLowerCase());
if(card.hidden)card.querySelector('video').pause();else n++}
document.querySelector('#count').textContent=n+' videos'}
for(const b of document.querySelectorAll('button'))b.onclick=()=>{document.querySelector('[aria-pressed=true]').setAttribute('aria-pressed','false');b.setAttribute('aria-pressed','true');group=b.textContent;filter()};
q.oninput=filter;filter();document.addEventListener('play',e=>{for(const v of document.querySelectorAll('video'))if(v!==e.target)v.pause()},true)
</script></html>"""
    (ROOT / "Proyectos.html").write_text(html, encoding="utf8")
    print(len(cards), "videos en Proyectos.html")


def main():
    os.chdir(ROOT)
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("accion", choices=["recursos","doctor","galeria","nuevo","python","ffprobe","plugins","instalar","marcas",*plugins.CAT])
    ap.add_argument("args", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    args = a.args
    if a.accion == "recursos":
        from plugins.recursos import main as recursos
        return recursos(args)
    if a.accion == "doctor":
        return doctor()
    if a.accion == "flow":
        from plugins.flow import main as flow
        return flow(args)
    if a.accion == "galeria":
        return galeria()
    if a.accion == "nuevo":
        if len(args)!=1:
            ap.error("nuevo requiere un nombre")
        return nuevo(args[0])
    if a.accion == "reanimate":
        if not args or args[0] not in ("capture","compare","easing","frames","gl","sheet"):
            ap.error("Usa capture, compare, easing, frames, gl o sheet")
    if a.accion=="plugins":
        return listado()
    if a.accion=="instalar":
        if len(args)!=1 or args[0] not in plugins.CAT:
            ap.error("Elige un plugin de cine.py plugins")
        plugins.install(args[0])
        print("Disponible",args[0])
        return
    if a.accion=="marcas":
        return run("node",ROOT/"scripts/agency-cli.mjs",*(args or ["status"]))
    if a.accion in ("ffmpeg","ffprobe"):
        return run(plugins.media(a.accion),*args)
    if a.accion=="python":
        plugins.install("forma")
        return run(PY,*args)
    if a.accion=="forma":
        mode = args[0] if args else "--help"
        if mode in ("sample","render","encode"):
            plugins.install("forma")
        if mode in ("encode","verify"):
            plugins.media_env()
        return run(PY if mode in ("sample","render","encode") else sys.executable,
                   FORMA/"scripts/production.py",*args)
    return plugins.launch(a.accion,args)


if __name__ == "__main__":
    os.environ["PYTHONIOENCODING"] = "utf-8"
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError,ValueError,sp.CalledProcessError) as err:
        sys.exit(str(err))
