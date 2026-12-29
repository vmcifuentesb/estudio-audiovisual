import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import plugins


class Estudio(unittest.TestCase):
    def test_reutiliza(self):
        with patch.object(plugins, "ready", return_value=True), patch("subprocess.run") as run:
            for name in plugins.CAT:
                plugins.install(name)
            run.assert_not_called()

    def test_sin_descargas(self):
        with patch.dict(os.environ, CINE_OFFLINE="1"), patch.object(plugins,"ready",return_value=False):
            for name in plugins.CAT:
                with self.assertRaises(ValueError):
                    plugins.install(name)

    def test_dependencias_aisladas(self):
        with patch.object(plugins,"ready",side_effect=[False,True]), patch("subprocess.run") as run, patch("shutil.which",return_value="npm"):
            plugins.install("canvas")
            run.assert_called_once()
            self.assertEqual(run.call_args.kwargs["cwd"],plugins.ROOT/"plugins/canvas")

    def test_manifiestos(self):
        for spec in plugins.CAT.values():
            if "dir" not in spec:
                continue
            path = plugins.ROOT/spec["dir"]
            lock = plugins.read(path/"package-lock.json")["packages"]
            self.assertIn("node_modules/"+spec["package"],lock)
            for key in ["dependencies","devDependencies"]:
                self.assertEqual(lock[""].get(key),plugins.read(path/"package.json").get(key))

    def test_proyecto_y_marcas(self):
        with tempfile.TemporaryDirectory() as d:
            base=Path(d)
            for file in ["cine.py","plugins/__init__.py","plugins/catalogo.json","scripts/agency-cli.mjs",
                         "agency.config.json",".agents/skills/motion-graphics-3d/scripts/production.py",".agents/skills/motion-graphics-3d/references/pc.json"]:
                (base/file).parent.mkdir(exist_ok=True,parents=True)
                shutil.copy2(plugins.ROOT/file,base/file)
            shutil.copytree(plugins.ROOT/"marcas/_template",base/"marcas/_template")
            def cli(*args):
                return subprocess.run([sys.executable,"cine.py",*args],cwd=base,capture_output=True,env=dict(os.environ,CINE_OFFLINE="1"))
            self.assertEqual(cli("nuevo","Demo").returncode,0)
            self.assertNotEqual(cli("nuevo","Demo").returncode,0)
            self.assertEqual(cli("forma","plan","Proyectos/Demo/3D/ejemplo-pc.json").returncode,0)
            self.assertFalse((base/".venv").exists())
            if shutil.which("node"):
                self.assertEqual(cli("marcas","new-brand","demo").returncode,0)
                self.assertEqual(cli("marcas","switch-single-brand","demo").returncode,0)
                self.assertEqual(plugins.read(base/".marca-local.json")["singleBrandDir"],"marcas/demo")
                self.assertFalse((base/"brand").exists())
                self.assertFalse(list(base.rglob("node_modules")))

class Flow(unittest.TestCase):
    def test_sin_instalacion(self):
        from plugins import flow
        with tempfile.TemporaryDirectory() as tmp, patch.object(flow,"ROOT",Path(tmp)), patch.object(flow,"connect") as connect, patch.object(flow,"prepare") as prepare:
            folder=Path(tmp)/"Proyectos"/"Demo"
            folder.mkdir(parents=True)
            (folder/"Brief.md").touch()
            args=["video","Demo","--modelo","lite","--texto","Prueba","--formato","9:16"]
            flow.main(args)
            with self.assertRaises(ValueError):
                flow.main(args+["--imagen","../fuera.png"])
            with patch.object(flow,"installed",return_value=False), self.assertRaises(ValueError):
                flow.main(args+["--usar-creditos"])
            self.assertFalse((folder/"Montaje").exists())
            connect.assert_not_called()
            prepare.assert_not_called()

    def test_mcp_simulado(self):
        from plugins import flow
        import asyncio
        class Simulador:
            def __init__(self):
                self.stdin=self.stdout=self
                self.calls=[]
                self.pro=False
            def write(self,buf):
                self.req=json.loads(buf)
                self.calls.append(self.req["params"].get("name",self.req["method"]))
            async def drain(self): pass
            async def readline(self):
                name=self.calls[-1]
                if name=="initialize":
                    data={"serverInfo":{"name":"flowagent","version":flow.SPEC["version"]}}
                elif name=="tools/list":
                    data={"tools":[{"name":n} for n in flow.TOOLS]}
                else:
                    status={"bridge":"ok","version":flow.SPEC["version"],"extension":"connected",
                            "plan":{"mcp":self.pro},"license":{"email":"privado"},
                            "tabs":[{"visible":True,"current":True,"noCredits":False}],"held":0,"queued":0,"running":0}
                    payload=status if name=="flowagent_status" else {"id":"123","status":"queued","prompt":"privado"}
                    data={"content":[{"type":"text","text":json.dumps(payload)}]}
                return json.dumps({"jsonrpc":"2.0","id":self.req["id"],"result":data}).encode()
        sim=Simulador()
        def run(action,payload):
            return asyncio.run(flow.operate(flow.Session(sim),action,payload))
        self.assertNotIn("privado",str(run("estado",{})))
        with self.assertRaises(ValueError):
            run("video",{})
        self.assertNotIn("generate_video",sim.calls)
        sim.pro=True
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(run("video",{"out_dir":folder}),{"id":"123","status":"queued"})
        self.assertEqual(sim.calls.count("generate_video"),1)
        self.assertNotIn("privado",str(run("trabajo",{"id":"123"})))

    def test_estado_ambiguo(self):
        from plugins.flow import status
        self.assertFalse(status({"tabs":[{},{}]})["pestaña_unica_visible"])
        self.assertFalse(status({"queued":1})["cola_libre"])
