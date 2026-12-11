"""Conservative evidence gate: unknown is blocked; no score is invented."""
import argparse,hashlib,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
WEIGHTS={'correctness':20,'simplicity':15,'architecture':10,'routing':10,'security':15,'tests':10,'tokens':10,'performance':5,'installation':5}
GATES=('critical_tests','schemas','security','secrets','no_blockers','independent_review','smoke','baseline','holdout')
def revision():
    h=hashlib.sha256()
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file() or any(x in ('.git','__pycache__','reports') for x in p.relative_to(ROOT).parts):continue
        h.update(str(p.relative_to(ROOT)).encode());h.update(b'\0');h.update(hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()
def gate(data, candidate):
    reasons=[]; score=None
    if data.get('revision')!=candidate: reasons.append('evidence revision mismatch')
    dimensions=data.get('dimensions',{})
    if all(isinstance(dimensions.get(k),dict) and isinstance(dimensions[k].get('points'),(int,float)) and not isinstance(dimensions[k]['points'],bool) and 0<=dimensions[k]['points']<=w and dimensions[k].get('evidence') for k,w in WEIGHTS.items()): score=sum(dimensions[k]['points'] for k in WEIGHTS)
    if score is None or score<=95: reasons.append('evidence-based score not strictly above 95')
    for name in GATES:
        g=data.get('gates',{}).get(name,{})
        if g.get('status')!='pass' or not g.get('evidence'):reasons.append('blocked gate: '+name)
    return {'revision':candidate,'score':score,'release_allowed':not reasons,'reasons':reasons}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path);a=p.parse_args();d=json.loads(a.evidence.read_text()) if a.evidence else {};r=gate(d,revision());print(json.dumps(r,indent=2));raise SystemExit(0 if r['release_allowed'] else 1)
