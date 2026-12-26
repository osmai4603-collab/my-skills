from __future__ import annotations
import json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'evaluation/snapshot_readonly.py'

class ReadOnlySnapshotTests(unittest.TestCase):
    def test_snapshot_and_verify_unchanged_tree(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td); src=base/'source'; out=base/'audit'; src.mkdir(); out.mkdir()
            (src/'plan.md').write_text('original',encoding='utf-8')
            snap=out/'before.json'
            a=subprocess.run([sys.executable,str(SCRIPT),'snapshot','--root',str(src),'--output',str(snap)],capture_output=True,text=True)
            self.assertEqual(a.returncode,0,a.stdout+a.stderr)
            b=subprocess.run([sys.executable,str(SCRIPT),'verify','--root',str(src),'--baseline',str(snap)],capture_output=True,text=True)
            self.assertEqual(b.returncode,0,b.stdout+b.stderr)

    def test_verify_emits_machine_readable_unchanged_proof(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td); src=base/'source'; out=base/'audit'; src.mkdir(); out.mkdir()
            (src/'plan.md').write_text('original',encoding='utf-8')
            snap=out/'before.json'; proof=out/'verification.json'
            subprocess.run([sys.executable,str(SCRIPT),'snapshot','--root',str(src),'--output',str(snap)],check=True,capture_output=True)
            result=subprocess.run([sys.executable,str(SCRIPT),'verify','--root',str(src),'--baseline',str(snap),'--output',str(proof)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stdout+result.stderr)
            data=json.loads(proof.read_text(encoding='utf-8'))
            self.assertEqual(data['status'],'UNCHANGED')
            self.assertEqual(data['baseline_tree_sha256'],data['current_tree_sha256'])
            self.assertEqual(data['baseline_snapshot_sha256'],__import__('hashlib').sha256(snap.read_bytes()).hexdigest())

    def test_changed_source_file_is_detected(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td); src=base/'source'; out=base/'audit'; src.mkdir(); out.mkdir()
            f=src/'plan.md'; f.write_text('original',encoding='utf-8'); snap=out/'before.json'
            subprocess.run([sys.executable,str(SCRIPT),'snapshot','--root',str(src),'--output',str(snap)],check=True,capture_output=True)
            f.write_text('modified',encoding='utf-8')
            b=subprocess.run([sys.executable,str(SCRIPT),'verify','--root',str(src),'--baseline',str(snap)],capture_output=True,text=True)
            self.assertEqual(b.returncode,1)

    def test_snapshot_refuses_output_inside_source_root(self):
        with tempfile.TemporaryDirectory() as td:
            src=Path(td); f=src/'plan.md'; f.write_text('x',encoding='utf-8')
            a=subprocess.run([sys.executable,str(SCRIPT),'snapshot','--root',str(src),'--output',str(src/'before.json')],capture_output=True,text=True)
            self.assertEqual(a.returncode,2)

    def test_tampered_snapshot_inventory_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td); src=base/'source'; out=base/'audit'; src.mkdir(); out.mkdir()
            (src/'plan.md').write_text('original',encoding='utf-8'); snap=out/'before.json'
            subprocess.run([sys.executable,str(SCRIPT),'snapshot','--root',str(src),'--output',str(snap)],check=True,capture_output=True)
            data=json.loads(snap.read_text(encoding='utf-8')); data['entries']['plan.md']['sha256']='0'*64
            snap.write_text(json.dumps(data),encoding='utf-8')
            result=subprocess.run([sys.executable,str(SCRIPT),'verify','--root',str(src),'--baseline',str(snap)],capture_output=True,text=True)
            self.assertEqual(result.returncode,2)
            self.assertIn('tree_sha256',result.stdout)

    def test_snapshot_rejects_wrong_root_identity(self):
        with tempfile.TemporaryDirectory() as td:
            base=Path(td); src=base/'source'; other=base/'other'; out=base/'audit'; src.mkdir(); other.mkdir(); out.mkdir()
            (src/'plan.md').write_text('original',encoding='utf-8'); snap=out/'before.json'
            subprocess.run([sys.executable,str(SCRIPT),'snapshot','--root',str(src),'--output',str(snap)],check=True,capture_output=True)
            result=subprocess.run([sys.executable,str(SCRIPT),'verify','--root',str(other),'--baseline',str(snap)],capture_output=True,text=True)
            self.assertEqual(result.returncode,2)
            self.assertIn('root_name',result.stdout)

if __name__=='__main__': unittest.main()
