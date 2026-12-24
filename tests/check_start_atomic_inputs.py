import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from check_start_atomic import build,sha
START=Path(sys.argv.pop(1));V1=Path(sys.argv.pop(1))
class Checks(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.p=Path(self.tmp.name)/'out'
        self.hashes=sha(START),sha(V1)
    def tearDown(self):
        self.assertEqual(self.hashes,(sha(START),sha(V1)));self.tmp.cleanup()
    def test_ch5(self):
        manifest=build(START,V1,self.p,('ch5',));self.assertEqual(manifest['game_rows'],84);self.assertTrue((self.p/'ch5.json').exists())
    def test_failure_after_write(self):
        with self.assertRaises(RuntimeError): build(START,V1,self.p,('ch5',),inject=True)
        self.assertFalse(self.p.exists())
    def test_old_result_unchanged(self):
        self.p.mkdir();p=self.p/'old.json';p.write_bytes(b'old')
        with self.assertRaises(FileExistsError): build(START,V1,self.p,('ch5',))
        self.assertEqual(p.read_bytes(),b'old')
    def test_invalid_chapter(self):
        with self.assertRaises(ValueError): build(START,V1,self.p,('invalid',))
        self.assertFalse(self.p.exists())
if __name__=='__main__':unittest.main(verbosity=2)
