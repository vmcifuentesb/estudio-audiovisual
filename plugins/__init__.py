"""ResoluciÃ³n local e instalaciÃ³n diferida de herramientas audiovisuales."""
import json
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAT = json.loads((ROOT / "plugins/catalogo.json").read_text(encoding="utf8"))
PY = ROOT / (".venv/Scripts/python.exe" if os.name=="nt" else ".venv/bin/python")
BUN = Path(shutil.which("bun") or "bun")
if BUN.suffix.lower() == ".cmd":
    BUN = BUN.parent / "node_modules/bun/bin/bun.exe"


def read(p):
    return json.loads(p.read_text(encoding="utf8"))


def npm_dir(name):
    spec = CAT[name]
    base = ROOT / spec["dir"]
    locked = read(base/"package-lock.json")["packages"]
    deps = read(base/"package.json")
    packages = {**deps.get("dependencies",{}), **deps.get("devDependencies",{})}
    for folder in [base, ROOT]:
        modules = folder/"node_modules"
        if all((modules/pkg/"package.json").is_file() and
               read(modules/pkg/"package.json")["version"] == locked["node_modules/"+pkg]["version"]
               for pkg in packages):
            return modules


def re_scripts():
    for path in [ROOT/".local/reanimate/scripts",Path.home()/".codex/skills/reanimate/scripts"]:
        if (path/"compare.ts").is_file():
            return path
    return ROOT/".local/reanimate/scripts"


def ready(name):
    spec = CAT[name]
    if name=="flow":
        from .flow import installed
        return installed()
    if name=="ffmpeg" and all(shutil.which(tool) for tool in ("ffmpeg","ffprobe")):
        return True
    if name=="reanimate":
        path = re_scripts()
        return bool(shutil.which(str(BUN))) and all((path/"node_modules"/pkg/"package.json").is_file()
            for pkg in ("pngjs","pixelmatch","playwright","ffmpeg-static"))
    if "python" in spec:
        if not PY.is_file():
            return False
        code = "from importlib.metadata import version; import json,sys; sys.exit(not all(version(k)==v for k,v in json.loads(sys.argv[1]).items()))"
        return sp.run([PY,"-c",code,json.dumps(spec["python"])],stderr=sp.DEVNULL).returncode==0
    return npm_dir(name) is not None


def install(name):
    if ready(name):
        return
    if os.getenv("CINE_OFFLINE")=="1":
        raise ValueError(f"{name} no estÃ¡ instalado. Desactiva CINE_OFFLINE para descargarlo.")
    print("Preparando",name,flush=True)
    spec = CAT[name]
    if name=="flow":
        from .flow import prepare
        prepare()
    elif "python" in spec:
        if not PY.exists():
            sp.run(["uv","venv","--python","3.11",ROOT/".venv"],check=True)
        sp.run(["uv","pip","install","--python",PY,*[f"{k}=={v}" for k,v in spec["python"].items()]],check=True)
    elif name=="reanimate":
        if not shutil.which(str(BUN)):
            raise ValueError("Instala Bun para utilizar Reanimate.")
        path = re_scripts()
        if not path.exists():
            repo = path.parent
            repo.mkdir(parents=True,exist_ok=True)
            for args in [["init"],["fetch","--depth=1",spec["repo"],spec["revision"]],["checkout","--detach",spec["revision"]]]:
                sp.run(["git",*args],cwd=repo,check=True)
        if path == ROOT/".local/reanimate/scripts":
            # El kit original espera su propio ffmpeg-static. Usar el del estudio.
            lib = path/"lib.ts"
            source = lib.read_text(encoding="utf8")
            marker = "export function ffmpegPath(): string {"
            if marker not in source:
                raise ValueError("Comprueba la versión de Reanimate y su adaptador FFmpeg")
            if "process.env.CINE_FFMPEG" not in source:
                lib.write_text(source.replace(marker,marker+'\n  if (process.env.CINE_FFMPEG) return process.env.CINE_FFMPEG;'),encoding="utf8")
            sp.run([BUN,"install","--frozen-lockfile","--ignore-scripts"],cwd=path,check=True)
        else:
            sp.run([BUN,"install","--frozen-lockfile"],cwd=path,check=True)
    else:
        folder = ROOT/spec["dir"]
        npm = shutil.which("npm.cmd" if os.name=="nt" else "npm")
        if not npm:
            raise ValueError("Instala Node.js con npm.")
        env = dict(os.environ, PUPPETEER_SKIP_DOWNLOAD="true")
        sp.run([npm,"ci","--include=dev","--no-audit","--no-fund"],cwd=folder,env=env,check=True)
    if not ready(name):
        raise ValueError("InstalaciÃ³n incompleta de "+name)


def media(tool):
    if shutil.which(tool):
        return shutil.which(tool)
    install("ffmpeg")
    pkg = npm_dir("ffmpeg")/("@"+tool+"-installer")/tool
    return sp.check_output(["node","-p","require(process.argv[1]).path",pkg],text=True).strip()


def media_env():
    for tool in ("ffmpeg","ffprobe"):
        folder = str(Path(media(tool)).parent)
        if folder not in os.environ["PATH"].split(os.pathsep):
            os.environ["PATH"] = folder+os.pathsep+os.environ["PATH"]


def launch(name,args):
    install(name)
    if name=="opencv":
        cmd = [PY]
    elif name=="reanimate":
        cmd = [BUN,re_scripts()/(args[0]+".ts")]
        if "--help" not in args and args[0] in ("capture","frames","compare","sheet"):
            os.environ["CINE_FFMPEG"] = str(media("ffmpeg"))
        if args[0]=="capture" and "--help" not in args and os.getenv("CINE_OFFLINE")!="1":
            sp.run([BUN,re_scripts()/"node_modules/playwright/cli.js","install","chromium"],check=True)
        args = args[1:]
    else:
        modules = npm_dir(name)
        spec = CAT[name]
        if name=="canvas":
            os.environ["NODE_PATH"] = os.pathsep.join(filter(None,[str(modules),os.getenv("NODE_PATH")]))
            cmd = ["node"]
        else:
            pkg = modules/spec["package"]
            entry = read(pkg/"package.json")["bin"]
            cmd = ["node",pkg/(entry if isinstance(entry,str) else entry[spec["bin"]])]
            if name=="motion-canvas" and args==["check"]:
                cmd,args = ["node",modules/"typescript/bin/tsc"],["--noEmit"]
            if name=="hyperframes" and args and args[0] in ("render","check","preview"):
                media_env()
    cwd = ROOT/name if name in ("motion-canvas","remotion") else ROOT
    if name=="remotion" and args and args[0] in ("studio","compositions","render","still","bundle"):
        browser = Path(os.environ.get("ProgramFiles","/opt"))/"Google/Chrome/Application/chrome.exe"
        if browser.is_file() and args[0] in ("compositions","render","still") and not any(
                str(arg).startswith("--browser-executable") for arg in args):
            args = [*args,"--browser-executable="+str(browser)]
        # Exponer composiciones privadas únicamente si no se indicó otra entrada.
        if (cwd/"src/index.local.ts").exists() and not any(
                str(arg).endswith((".tsx",".ts",".jsx",".js",".mjs")) or str(arg).startswith(("https://","http://"))
                for arg in args[1:]):
            args = [args[0],"src/index.local.ts",*args[1:]]
    sp.run([*cmd,*args],cwd=cwd,check=True)
