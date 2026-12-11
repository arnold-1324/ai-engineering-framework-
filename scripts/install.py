"""Install a curated project-local copy; refuse collisions and changed-file removal."""
import argparse, hashlib, json, shutil, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; PLUGIN=ROOT/'plugins/engineering-core'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def install(target, profile):
    target=target.resolve(); target.mkdir(parents=True,exist_ok=True)
    manifest=target/'.engineering-framework-install.json'
    if manifest.exists(): raise ValueError('Already installed; uninstall first')
    cfg=json.loads((ROOT/'profiles'/profile/'profile.json').read_text()); domains=cfg['domains']
    index=json.loads((ROOT/'registry/skill-index.json').read_text())
    files={}
    for skill in index:
        if skill['domain'] in domains or skill['name'] in ('secure-coding','automated-testing','token-optimization','release-validation'):
            d=ROOT/skill['path'];
            for p in d.parent.rglob('*'):
                if p.is_file(): files[Path('.claude/skills')/d.parent.name/p.relative_to(d.parent)]=p
    for p in (PLUGIN/'agents').glob('*.md'): files[Path('.claude/agents')/p.name]=p
    for p in (ROOT/'.claude/rules').glob('*.md'): files[Path('.claude/rules')/('engineering-'+p.name)]=p
    # Do not change existing CLAUDE.md or native settings; keep an explicit instruction file.
    files[Path('.claude/rules/engineering-constitution.md')]=ROOT/'CLAUDE.md'
    for path in files:
        dest=target/path
        if dest.exists() or dest.is_symlink() or any(p.is_symlink() for p in dest.parents if p!=target): raise ValueError(f'Collision or symlink: {path}')
    written=[]
    try:
        for path,src in files.items():
            dest=target/path;dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as f: f.write(src.read_bytes())
            written.append(dest)
        manifest.write_text(json.dumps({'profile':profile,'files':{str(p):digest(target/p) for p in files}},indent=2))
    except Exception:
        for p in written: p.unlink(missing_ok=True)
        raise
    return len(files)
def uninstall(target):
    target=target.resolve(); manifest=target/'.engineering-framework-install.json'; data=json.loads(manifest.read_text()); files=data['files']
    for rel,expected in files.items():
        p=target/rel
        if not p.resolve().is_relative_to(target) or not Path(rel).parts or Path(rel).parts[0]!='.claude' or p.is_symlink(): raise ValueError(f'Unsafe manifest path: {rel}')
        if not p.is_file() or digest(p)!=expected: raise ValueError(f'Missing or changed file: {rel}; no files removed')
    for rel in files:
        p=target/rel;p.unlink()
        for d in p.parents:
            if d==target:break
            try:d.rmdir()
            except OSError:break
    manifest.unlink();return len(files)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['install','uninstall']);p.add_argument('target',type=Path);p.add_argument('--profile',default='minimal',choices=[x.name for x in (ROOT/'profiles').iterdir() if x.is_dir()]);a=p.parse_args()
    try:print(f'{a.action}: {install(a.target,a.profile) if a.action=="install" else uninstall(a.target)} files')
    except (OSError,ValueError) as e:print(str(e),file=sys.stderr);sys.exit(1)
