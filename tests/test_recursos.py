from pathlib import Path
import json
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from plugins import recursos as r


class Recursos(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()
        self.inbox=self.root/"Downloads"
        self.inbox.mkdir()
        self.project=self.root/"Proyectos"/"Demo_del_Rio"
        self.project.mkdir(parents=True)
        (self.project/"Brief.md").touch()
        self.dest=self.project/"Montaje"/"Flow"
        projects=patch.object(r,"PROJECTS",self.project.parent)
        projects.start()
        self.addCleanup(projects.stop)
        r.main(["registrar",self.project.name,"--alias","Camera above river","--tamano","720","1280","--segundos","8"])
        self.monitor=r.Monitor(self.inbox)

    def test_ambiguo(self):
        a,b=Path("uno"),Path("dos")
        rule={"alias":["Demo del río"]}
        with self.assertRaises(ValueError):
            r.match(Path("Demo_del_Rio (2).mp4"),[(a,rule),(b,rule)])
        self.assertIsNone(r.match(Path("otro.mp4"),[(a,rule)]))

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"Falta FFmpeg")
    def test_descarga_completa(self):
        original=self.root/"control.mp4"
        subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","testsrc2=size=720x1280:rate=24",
            "-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t","8","-c:v","libx264",
            "-preset","ultrafast","-threads","3","-c:a","aac",original],check=True)
        clip=self.inbox/"Camera_above_river_delta.mp4"
        partial=Path(str(clip)+".crdownload")
        partial.touch()
        clip.write_bytes(original.read_bytes()[:100])
        self.monitor.scan()
        self.assertEqual(self.monitor.scan(),0)
        partial.unlink()
        self.monitor.scan()
        self.assertEqual(self.monitor.scan(),0)
        shutil.copy2(original,clip)
        self.assertEqual(self.monitor.scan(),0)
        self.assertEqual(self.monitor.scan(),1)
        out=self.dest/"Escena_001.mp4"
        self.assertEqual(out.read_bytes(),original.read_bytes())
        data=json.loads(out.with_suffix(".json").read_text(encoding="utf8"))
        self.assertEqual(data["video"]["width"],720)
        self.assertEqual(data["audio"][0]["codec_name"],"aac")
        shutil.copy2(original,self.inbox/"Demo_del_Rio (1).mp4")
        self.monitor.scan()
        self.assertEqual(self.monitor.scan(),0)
        self.assertEqual(len(list(self.dest.glob("*.mp4"))),1)
        self.assertTrue(clip.is_file())
        with self.assertRaises(ValueError):
            r.inspect(out,{"segundos":15})
        with self.assertRaises(ValueError):
            r.inspect(out,{"tamano":[1280,720]})
