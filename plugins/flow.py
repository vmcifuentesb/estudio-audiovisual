"""Cliente MCP acotado para FlowAGENT. No instala ni inicia el proveedor al previsualizar."""
import argparse
import asyncio
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import urllib.request
import uuid

from . import CAT, ROOT

SPEC = CAT["flow"]
BASE = ROOT / ".local" / "flow" / SPEC["version"]
PACKAGE = BASE / "node_modules/flowagent"
ENTRY = PACKAGE / "bin/flowagent.js"
TOOLS = {"flowagent_status", "generate_video", "get_job"}


def installed():
    manifest = PACKAGE / "package.json"
    return (ENTRY.is_file() and manifest.is_file() and
            json.loads(manifest.read_text(encoding="utf8")).get("version") == SPEC["version"])


def prepare():
    """Solo para el comando explícito instalar. No ejecuta setup ni scripts de npm."""
    npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
    if not npm or not shutil.which("node"):
        raise ValueError("Se requiere Node.js 20+ con npm.")
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / "flowagent.tgz"
        with urllib.request.urlopen(SPEC["url"],timeout=30) as response:
            content = response.read(16 * 1024 * 1024)
        if hashlib.sha256(content).hexdigest() != SPEC["sha256"]:
            raise ValueError("El paquete cambió. Revisa la nueva versión antes de instalar.")
        archive.write_bytes(content)
        BASE.mkdir(parents=True,exist_ok=True)
        subprocess.run([npm,"install","--prefix",str(BASE),"--offline","--ignore-scripts",
                        "--no-audit","--no-fund","--no-save","--no-package-lock",str(archive)],check=True)


def video_args(a):
    projects = (ROOT/"Proyectos").resolve()
    folder = (projects/a.proyecto).resolve()
    if (not projects.is_relative_to(ROOT) or not a.proyecto.isidentifier()
            or folder.parent != projects or not (folder/"Brief.md").is_file()):
        raise ValueError("Indica un proyecto creado con cine.py nuevo.")
    out = (folder/"Montaje"/"Flow").resolve()
    if not out.is_relative_to(folder) or not a.texto.strip():
        raise ValueError("Destino o texto inválido.")
    spec = dict(prompt=a.texto.strip(), model=a.modelo, aspect=a.formato, count=1,
                wait=False, out_dir=str(out), size="original")
    if a.imagen:
        refs = (folder/"Referencias").resolve()
        image = (refs/a.imagen).resolve()
        if (not refs.is_relative_to(folder) or not image.is_relative_to(refs)
                or not image.is_file() or image.suffix.lower() not in {".png",".jpg",".jpeg",".webp"}):
            raise ValueError("Usa una imagen PNG, JPEG o WebP de Referencias del proyecto.")
        spec["first_frame"] = str(image)
    return spec


class Session:
    def __init__(self, process):
        self.process = process
        self.seq = 0

    async def send(self, method, params, notify=False):
        self.seq += 1
        body = {"jsonrpc":"2.0","method":method,"params":params}
        if not notify:
            body["id"] = self.seq
        self.process.stdin.write((json.dumps(body)+"\n").encode())
        await self.process.stdin.drain()
        if notify:
            return
        while True:
            line = await self.process.stdout.readline()
            if not line:
                raise ValueError("FlowAGENT cerró la conexión.")
            msg = json.loads(line)
            if msg.get("id") != self.seq:
                continue
            if "error" in msg or "result" not in msg:
                raise ValueError("Falló la solicitud MCP. Comprueba la versión del conector.")
            return msg["result"]

    async def start(self):
        hello = await self.send("initialize",{"protocolVersion":"2025-06-18","capabilities":{},
            "clientInfo":{"name":"estudio-audiovisual","version":"1.0"}})
        server = hello.get("serverInfo",{})
        if server.get("name")!="flowagent" or server.get("version")!=SPEC["version"]:
            raise ValueError("Servidor MCP inesperado.")
        await self.send("notifications/initialized",{},True)
        tools = await self.send("tools/list",{})
        if not TOOLS.issubset({t["name"] for t in tools["tools"]}):
            raise ValueError("Faltan herramientas de FlowAGENT.")

    async def call(self, name, payload):
        if name not in TOOLS:
            raise ValueError("Herramienta no permitida.")
        res = await self.send("tools/call",{"name":name,"arguments":payload})
        if res.get("isError"):
            raise ValueError("FlowAGENT rechazó la operación. Revisa el estado antes de reintentar.")
        return json.loads(res["content"][0]["text"])


def status(data):
    tabs = data.get("tabs",[])
    tab = tabs[0] if len(tabs)==1 else {}
    return {"puente":data.get("bridge")=="ok" and data.get("version")==SPEC["version"],
            "extension":data.get("extension")=="connected",
            "pestaña_unica_visible":bool(tab.get("visible") and tab.get("current")),
            "permiso_mcp":data.get("plan",{}).get("mcp") is True,
            "sin_aviso_de_creditos_agotados":tab.get("noCredits") is False,
            "cola_libre":all(data.get(k)==0 for k in ("queued","running","held"))}


async def operate(session, action, payload):
    await session.start()
    if action=="probar":
        return {"MCP":"compatible","cuenta":"sin comprobar"}
    if action=="trabajo":
        job = await session.call("get_job",payload)
    else:
        view = status(await session.call("flowagent_status",{}))
        if action=="estado":
            return view
        if not all(view.values()):
            raise ValueError("Generación bloqueada. Revisa " + ", ".join(k for k,v in view.items() if not v))
        Path(payload["out_dir"]).mkdir(exist_ok=True,parents=True)
        job = await session.call("generate_video",payload)
    return {key:job[key] for key in ("id","status","files") if key in job}


async def connect(action,payload):
    env = {k:v for k,v in os.environ.items() if k.upper() in {
        "PATH","USERPROFILE","HOME","TEMP","TMP","SYSTEMROOT","LOCALAPPDATA","APPDATA","WINDIR","PATHEXT"}}
    proc = await asyncio.create_subprocess_exec("node",str(ENTRY),"mcp",cwd=BASE,env=env,
        stdin=asyncio.subprocess.PIPE,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.DEVNULL,
        limit=1024*1024)
    try:
        return await asyncio.wait_for(operate(Session(proc),action,payload),timeout=50)
    except (TimeoutError,ConnectionError) as exc:
        raise ValueError("No se confirmó la respuesta. Revisa Flow antes de repetir el pedido.") from exc
    finally:
        if proc.returncode is None:
            proc.terminate()
        await proc.wait()


def main(args):
    ap = argparse.ArgumentParser(prog="cine.py flow")
    commands = ap.add_subparsers(dest="accion",required=True)
    commands.add_parser("probar",help="Comprueba el protocolo local sin solicitar una generación")
    commands.add_parser("estado",help="Consulta el puente de FlowAGENT si está instalado")
    commands.add_parser("trabajo").add_argument("id",type=uuid.UUID)
    video = commands.add_parser("video",help="Vista previa local salvo autorización explícita")
    video.add_argument("proyecto")
    video.add_argument("--texto",required=True)
    video.add_argument("--modelo",choices=["lite","fast","quality","omni"],required=True)
    video.add_argument("--formato",choices=["9:16","16:9"],required=True)
    video.add_argument("--imagen",help="Archivo relativo a Referencias")
    video.add_argument("--usar-creditos",action="store_true")
    a = ap.parse_args(args)
    payload = {}
    if a.accion=="video":
        payload = video_args(a)
        if not a.usar_creditos:
            print(json.dumps({"vista_previa":True,"enviado":False,"pedido":payload},ensure_ascii=False,indent=2))
            return
    elif a.accion=="trabajo":
        payload = {"id":str(a.id)}
    if not installed():
        if a.accion=="estado":
            print("Plugin preparado. FlowAGENT sin instalar. Cuenta sin comprobar.")
            return
        raise ValueError("FlowAGENT no instalado. Consulta FLOW.md para activarlo.")
    if os.getenv("CINE_OFFLINE")=="1" and a.accion!="probar":
        raise ValueError("CINE_OFFLINE bloquea la conexión con Flow.")
    print(json.dumps(asyncio.run(connect(a.accion,payload)),ensure_ascii=False,indent=2))
