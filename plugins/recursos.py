"""Importador local de clips de Flow. Nunca solicita recursos de red."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
from contextlib import contextmanager

from . import ROOT

STATE = ROOT / ".local" / "recursos"
PROJECTS = ROOT / "Proyectos"


def norm(text):
    simple = unicodedata.normalize("NFKD", text.casefold())
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in simple if not unicodedata.combining(c))).strip()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(f.name, path)


def rules():
    for p in PROJECTS.glob("*/Flow.json"):
        project = p.parent
        if project.resolve() != project.absolute() or not (project/"Brief.md").is_file():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8-sig"))
            if not isinstance(data, dict) or not isinstance(data.get("alias"), list):
                raise ValueError()
            yield project, data
        except (ValueError, OSError):
            print("Revisar", p, flush=True)


def match(path, configs):
    name = norm(path.stem)
    matches = []
    for project, rule in configs:
        for label in rule["alias"]:
            key = norm(str(label))
            if len(key)>=5 and (name==key or name.startswith(key+" ") or
                                (" "+key+" ") in (" "+name+" ")):
                matches.append((project, rule))
                break
    if len(matches)>1:
        raise ValueError("Nombre ambiguo entre proyectos")
    return matches[0] if matches else None


def signature(path):
    s = path.stat()
    return s.st_size, s.st_mtime_ns


def run(tool, *args):
    result = subprocess.run([tool,"-v","error","-nostdin",*args] if tool=="ffmpeg" else
                            [tool,"-v","error",*args], capture_output=True, timeout=180)
    if result.returncode or result.stderr.strip():
        raise ValueError(f"{tool} no pudo validar el archivo completo")
    return result.stdout


def inspect(path, rule):
    args = ["-protocol_whitelist","file","-f","mov","-i",str(path)]
    data = json.loads(run("ffprobe",*args,"-show_entries",
        "stream=codec_type,codec_name,width,height,avg_frame_rate,duration:format=duration","-of","json"))
    streams = data.get("streams",[])
    video = next((s for s in streams if s["codec_type"]=="video"),None)
    if not video:
        raise ValueError("Sin pista de video")
    duration = float(video.get("duration",data.get("format",{}).get("duration",0)))
    if not math.isfinite(duration) or duration<=0:
        raise ValueError("Duración inválida")
    if rule.get("segundos") and abs(duration-float(rule["segundos"]))>0.3:
        raise ValueError("Duración distinta de la esperada")
    if rule.get("tamano") and [video.get("width"),video.get("height")]!=rule["tamano"]:
        raise ValueError("Resolución distinta de la esperada")
    run("ffmpeg","-xerror",*args,"-map","0:v:0","-map","0:a?","-f","null","-")
    return {"segundos":duration,"video":video,"audio":[s for s in streams if s["codec_type"]=="audio"]}


def ingest(src, project, rule, before):
    dest = project/"Montaje"/"Flow"
    if dest.resolve()!=dest.absolute():
        raise ValueError("Destino redirigido")
    dest.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest,prefix=".importando-") as tmp:
        stage = Path(tmp)/"entrada.part"
        shutil.copyfile(src,stage)
        if signature(src)!=before or stage.stat().st_size!=before[0]:
            raise ValueError("La descarga todavía cambia")
        with stage.open("rb") as f:
            digest = hashlib.file_digest(f,"sha256").hexdigest()
        for record in dest.glob("Escena_*.json"):
            if json.loads(record.read_text(encoding="utf8")).get("sha256")==digest:
                existing=record.with_suffix(".mp4")
                if existing.is_file():
                    with existing.open("rb") as f:
                        if hashlib.file_digest(f,"sha256").hexdigest()==digest:
                            return "Duplicado", existing
        metadata = inspect(stage, rule)
        if signature(src)!=before:
            raise ValueError("La descarga cambió durante la validación")
        index = 1
        while any(dest.glob(f"Escena_{index:03d}.*")):
            index+=1
        target=dest/f"Escena_{index:03d}.mp4"
        metadata.update(archivo=target.name,origen=src.name,sha256=digest,estado="listo para montaje")
        # Publicación sin sobrescribir archivos, en el mismo volumen.
        if os.name == "nt":
            stage.rename(target)  # Windows rechaza un destino existente.
        else:
            os.link(stage,target)
        write_json(target.with_suffix(".json"),metadata)
        return "Importado",target


class Monitor:
    def __init__(self, folder):
        self.folder=folder
        self.seen={}
        self.done={}

    def scan(self):
        configs=list(rules())
        count=0
        current=set()
        for src in self.folder.iterdir():
            if src.suffix.lower()!=".mp4" or src.is_symlink() or not src.is_file():
                continue
            if any(Path(str(src)+ext).exists() for ext in [".part",".crdownload",".tmp"]):
                self.seen.pop(src,None)
                continue
            current.add(src)
            try:
                selected=match(src,configs)
                if not selected:
                    continue
                project,rule=selected
                sig=signature(src)
                key=(sig,project,json.dumps(rule,sort_keys=True))
                if self.done.get(src)==key or not sig[0]:
                    continue
                if self.seen.get(src)!=key:
                    self.seen[src]=key
                    continue
                result,target=ingest(src,project,rule,sig)
                self.done[src]=key
                print(result,target,flush=True)
                count+=result=="Importado"
            except (ValueError,OSError,subprocess.TimeoutExpired) as exc:
                if isinstance(exc,ValueError) and src in self.seen:
                    self.done[src]=self.seen[src]
                print("Pendiente",src.name,exc,flush=True)
        for table in [self.seen,self.done]:
            for src in list(table):
                if src not in current:
                    del table[src]
        return count


@contextmanager
def lock():
    STATE.mkdir(parents=True,exist_ok=True)
    with (STATE/"monitor.lock").open("a+b") as f:
        f.seek(0)
        try:
            if os.name=="nt":
                import msvcrt
                msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
            else:
                import fcntl
                fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except OSError as exc:
            raise ValueError("Ya hay un gestor en ejecución") from exc
        yield


def build_extension():
    source = ROOT / "plugins" / "flow-chrome"
    target = ROOT / ".local" / "flow-chrome"
    projects = []
    for folder, rule in rules():
        if not folder.name.isidentifier() or len(norm(folder.name)) < 5:
            continue
        brief = (folder / "Brief.md").read_text(encoding="utf-8-sig")
        ids = re.findall(r"https://flow\.google\.com/project/([0-9a-fA-F-]{36})(?=[/?#)\s]|$)", brief)
        projects.append(dict(name=folder.name, ids=sorted(set(ids)), aliases=rule["alias"]))
    target.mkdir(parents=True, exist_ok=True)
    for file in source.iterdir():
        if file.suffix in {".js", ".html", ".json", ".css"}:
            shutil.copyfile(file, target / file.name)
    (target / "projects.js").write_text("const projects = " + json.dumps(projects) + ";\n", encoding="utf8")
    print(target, len(projects), "proyectos")
    return target


def main(args):
    ap=argparse.ArgumentParser(prog="cine.py recursos")
    cmds=ap.add_subparsers(dest="accion",required=True)
    reg=cmds.add_parser("registrar")
    reg.add_argument("proyecto")
    reg.add_argument("--alias",action="append",default=[])
    reg.add_argument("--tamano",nargs=2,type=int)
    reg.add_argument("--segundos",type=float)
    for cmd in ("vigilar","escanear"):
        p=cmds.add_parser(cmd)
        p.add_argument("--entrada",type=Path,default=Path.home()/"Downloads")
    cmds.add_parser("estado")
    cmds.add_parser("extension")
    cmds.add_parser("detener")
    a=ap.parse_args(args)
    if a.accion=="extension":
        build_extension()
        return
    if a.accion=="registrar":
        folder=PROJECTS/a.proyecto
        if not a.proyecto.isidentifier() or not (folder/"Brief.md").is_file() or folder.resolve()!=folder.absolute():
            ap.error("Selecciona un proyecto existente creado con cine.py nuevo")
        aliases=[a.proyecto,*a.alias]
        if not any(len(norm(k))>=5 for k in aliases):
            ap.error("Usa nombres distintivos con al menos cinco caracteres")
        write_json(folder/"Flow.json",dict(alias=aliases,tamano=a.tamano,segundos=a.segundos))
        print("Registrado",a.proyecto)
        return
    info=STATE/"estado.json"
    stop=STATE/"detener"
    if a.accion=="estado":
        try:
            with lock():
                print("Monitor detenido")
        except ValueError:
            print(info.read_text(encoding="utf8") if info.exists() else "Gestor ocupado")
        for folder,_ in rules():
            print(folder.name,len(list((folder/"Montaje/Flow").glob("Escena_*.mp4"))),"clips")
        return
    if a.accion=="detener":
        STATE.mkdir(parents=True,exist_ok=True)
        stop.touch()
        return
    if not a.entrada.is_dir() or not all(shutil.which(t) for t in ("ffmpeg","ffprobe")):
        ap.error("Comprueba la carpeta, FFmpeg y FFprobe en PATH")
    with lock():
        monitor=Monitor(a.entrada.resolve())
        stop.unlink(missing_ok=True)
        if a.accion=="escanear":
            monitor.scan()
            time.sleep(3)
            print("Nuevos",monitor.scan())
            return
        try:
            while not stop.exists():
                write_json(info,dict(pid=os.getpid(),entrada=str(monitor.folder),estado="vigilando",hora=time.strftime("%Y-%m-%d %H:%M:%S")))
                monitor.scan()
                time.sleep(4)
        finally:
            write_json(info,dict(estado="detenido"))
