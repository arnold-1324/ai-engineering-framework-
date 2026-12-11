"""Deterministic candidate selection; the agent confirms semantic relevance."""
import argparse, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def route(task, paths=(), limit=None, profile=None):
    config = json.loads((ROOT/'registry/routing-rules.json').read_text())
    skills = json.loads((ROOT/'registry/skill-index.json').read_text())
    text = (' '.join([task,*paths])).casefold()
    def match(word):
        return bool(re.search(r'(?<!\w)'+re.escape(word.casefold())+r'(?!\w)',text))
    domains = None
    if profile:
        domains = json.loads((ROOT/'profiles'/profile/'profile.json').read_text())['domains']
    limit = config['max_skills'] if limit is None else limit
    if not 1 <= limit <= len(skills): raise ValueError('invalid limit')
    complex_task = any(match(k) for k in config['complex'])
    risk = any(match(k) for k in config['high_risk'])
    scores = []
    for skill in skills:
        if domains is not None and skill['domain'] not in domains and skill['domain']!='security-release': continue
        hits = [k for k in skill['keywords'] if match(k)]
        score = sum(2+len(k.split()) for k in hits)
        if match(skill['name']): score += 8
        if complex_task and skill['name'] in ('principal-architect','requirements-discovery'): score += 100
        if risk and skill['name']=='secure-coding': score += 90
        if score: scores.append((score,skill['name'],hits))
    selected = sorted(scores,key=lambda x:(-x[0],x[1]))[:limit]
    if not selected: selected=[(0,'code-quality',[])]
    return {'complex':complex_task,'high_risk':risk,'candidates':[{'name':n,'score':s,'matches':h} for s,n,h in selected], 'advisory':True}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('task');p.add_argument('--path',action='append',default=[]);p.add_argument('--limit',type=int);p.add_argument('--profile',choices=[x.name for x in (ROOT/'profiles').iterdir() if x.is_dir()]);a=p.parse_args()
    print(json.dumps(route(a.task,a.path,a.limit,a.profile),indent=2))
