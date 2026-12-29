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
