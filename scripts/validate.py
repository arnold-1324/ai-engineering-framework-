"""Offline structural checks for the generated schema subset, not vendor validation."""
import json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def validate():
    errors=[]; idx=json.loads((ROOT/'registry/skill-index.json').read_text()); names=set()
    for item in idx:
        n=item['name']; p=ROOT/item['path']
        if n in names or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',n) or len(n)>64: errors.append(f'Invalid or duplicate name: {n}')
        names.add(n)
        if not p.is_file(): errors.append(f'Missing {p}');continue
        raw=p.read_text(); parts=raw.split('---\n',2)
        if len(parts)!=3 or parts[0] or f'name: {n}\n' not in parts[1] or p.parent.name!=n: errors.append(f'Invalid frontmatter: {n}');continue
        try:
            description=json.loads(re.search(r'^description: (.+)$',parts[1],re.M).group(1))
            if not isinstance(description,str) or not 1<=len(description)<=1024 or description!=item['description']: errors.append(f'Description: {n}')
        except Exception: errors.append(f'Description parse: {n}')
        for heading in ['Trigger and scope','Inputs','Workflow','Decision criteria and failure modes','Verification','Output','On-demand references']:
            if '## '+heading+'\n' not in parts[2]: errors.append(f'Missing {heading}: {n}')
    actual={x.parent.name for x in ROOT.glob('plugins/engineering-core/skills/*/SKILL.md')}
    if names!=actual or len(names)!=119: errors.append('Catalog mismatch')
    for p in ROOT.rglob('*.json'):
        try: json.loads(p.read_text())
        except Exception as e: errors.append(f'{p}: {e}')
    m=json.loads((ROOT/'.claude-plugin/marketplace.json').read_text());plugin=json.loads((ROOT/'plugins/engineering-core/.claude-plugin/plugin.json').read_text())
    for p in m['plugins']:
        if not (ROOT/p['source'] / '.claude-plugin/plugin.json').is_file() or p['name']!=plugin['name']: errors.append('Marketplace source mismatch')
    agents=list(ROOT.glob('plugins/engineering-core/agents/*.md'))
    if len(agents)!=10: errors.append('Agent count')
    for p in agents:
        raw=p.read_text()
        if not raw.startswith(f'---\nname: {p.stem}\n') or '\ntools: ' not in raw: errors.append(f'Agent schema {p.name}')
        if p.stem.endswith('reviewer') and 'tools: Read, Grep, Glob\n' not in raw: errors.append(f'Reviewer privileges: {p.name}')
    return {'skills':len(names),'agents':len(agents),'profiles':len(list(ROOT.glob('profiles/*/profile.json'))),'errors':errors,'scope':'offline structural subset'}
if __name__=='__main__':
    result=validate();print(json.dumps(result,indent=2));sys.exit(bool(result['errors']))
