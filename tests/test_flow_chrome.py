"""Prueba sin cuenta, con perfil temporal y un servidor exclusivo de localhost."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import unittest
from unittest.mock import patch

from plugins import recursos as r

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


@unittest.skipUnless(sync_playwright and shutil.which("ffmpeg") and shutil.which("ffprobe"), "Requiere Playwright, FFmpeg y FFprobe")
class ChromeFlow(unittest.TestCase):
    def test_local(self):
        with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
            chrome = Path(os.getenv("CHROMIUM_TEST", pw.chromium.executable_path))
            if not chrome.exists():
                self.skipTest("Falta Chromium")
            root = Path(tmp).resolve()
            with patch.object(r, "ROOT", root), patch.object(r, "PROJECTS", root/"Proyectos"):
                shutil.copytree(Path(__file__).resolve().parents[1]/"plugins/flow-chrome", root/"plugins/flow-chrome")
                self.check_download(root, pw, chrome)

    def check_download(self, root, pw, chrome):
        uid = "11111111-2222-3333-4444-555555555555"
        project = r.PROJECTS/"Demo_del_Rio"
        project.mkdir(parents=True)
        (project/"Brief.md").write_text("https://flow.google.com/project/"+uid)
        r.main(["registrar", project.name, "--tamano", "720","1280","--segundos","8"])
        ext = r.build_extension()
        inbox = root/"Downloads"
        inbox.mkdir()
        web = root/"web"
        page = web/"project"/uid
        page.mkdir(parents=True)
        (page/"index.html").write_text('<a download href="/video.mp4">MP4</a>')
        clip = web/"video.mp4"
        subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=c=green:s=720x1280:r=24",
                        "-t","8","-c:v","libx264","-preset","ultrafast",clip],check=True)
        with ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(web))) as server:
            threading.Thread(target=server.serve_forever,daemon=True).start()
            origin = "http://127.0.0.1:"+str(server.server_port)
            worker = ext/"worker.js"
            worker.write_text(worker.read_text(encoding="utf8").replace("https://flow.google.com",origin), encoding="utf8")
            prefs = root/"profile/Default/Preferences"
            prefs.parent.mkdir(parents=True)
            prefs.write_text(json.dumps({"download":{"default_directory":str(inbox),"prompt_for_download":False}}))
            try:
                with pw.chromium.launch_persistent_context(str(root/"profile"),executable_path=str(chrome),
                        headless=True,accept_downloads=True,args=["--headless=new","--disable-extensions-except="+str(ext),
                        "--load-extension="+str(ext),"--disable-background-networking"]) as ctx:
                    sw = ctx.service_workers[0] if ctx.service_workers else ctx.wait_for_event("serviceworker",timeout=6000)
                    item = dict(filename="video.mp4",id=1,referrer=origin+"/project/"+uid)
                    for changes in [dict(incognito=True),dict(filename="otro.txt"),dict(referrer=""),
                                    dict(referrer="https://example.invalid/project/"+uid),dict(referrer=origin+"/project/otro")]:
                        self.assertIsNone(sw.evaluate("item => identify(item)",item|changes))
                    self.assertEqual(sw.evaluate("item => identify(item)",item)["filename"],"Demo_del_Rio_Flow_1.mp4")
                    tab = ctx.pages[0]
                    ctx.new_cdp_session(tab).send("Browser.setDownloadBehavior", {"behavior":"default"})
                    tab.goto(item["referrer"]+"/")
                    tab.click("a")
                    for _ in range(50):
                        if list(inbox.glob("Demo_del_Rio_Flow_*.mp4")):
                            break
                        tab.wait_for_timeout(100)
                    self.assertTrue(list(inbox.glob("Demo_del_Rio_Flow_*.mp4")),list(inbox.iterdir()))
            finally:
                server.shutdown()
        monitor = r.Monitor(inbox)
        self.assertEqual(monitor.scan(),0)
        self.assertEqual(monitor.scan(),1)
        self.assertEqual((project/"Montaje/Flow/Escena_001.mp4").read_bytes(),clip.read_bytes())
