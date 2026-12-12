# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_plan(self):
        self.assertEqual(run(E)["frames"],2)
    def test_cpu(self):
        self.assertEqual(run(E)["device"],"CPU")
    def test_start(self):
        self.assertRaises(ValueError,run,dict(E,start=0))
    def test_limit(self):
        self.assertRaises(ValueError,run,dict(E,end=13))
    def test_dimension(self):
        self.assertRaises(ValueError,run,dict(E,height=1024))
    def test_unknown(self):
        self.assertRaises(ValueError,run,dict(E,command="demo"))
    def test_path(self):
        from core import execute
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"not-blender";p.touch();self.assertRaises(OSError,execute,E,p,Path(d)/"missing.blend",Path(d)/"out")
    def test_single(self):
        self.assertEqual(run(dict(E,end=1))["frames"],1)
