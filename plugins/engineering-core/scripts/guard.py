"""Bounded advisory guard, not a shell parser or security boundary."""
import json,re,sys
from pathlib import PurePath

def check(event):
    tool=event.get('tool_name'); data=event.get('tool_input',{})
    if not isinstance(data,dict): return 'Invalid tool input'
    if tool in ('Read','Edit','Write','MultiEdit'):
        path=str(data.get('file_path','')).replace('\\','/'); parts=PurePath(path).parts
        if any(p=='.env' or (p.startswith('.env.') and p not in ('.env.example','.env.sample')) or p in ('.ssh','.aws','.git','secrets') for p in parts): return 'Sensitive path requires explicit separate authorization'
    if tool=='Bash':
        cmd=str(data.get('command',''))
        if len(cmd)>12000: return 'Command exceeds bounded guard input'
        if re.search(r'\b(?:curl|wget)\b[^\n;]*\|\s*(?:sudo\s+)?(?:ba|z|da)?sh\b|\bgit\s+push\b[^\n;]*\s--force(?:\b|-)|\bterraform\s+(?:apply|destroy)\b|\brm\s+-[a-zA-Z]*r[a-zA-Z]*f[a-zA-Z]*\s+/(?:\s|$)|\b(?:printenv|env)\s*(?:$|[;|])',cmd): return 'Potentially destructive or secret-exposing command; obtain approval and use native permission controls'
    return None
if __name__=='__main__':
    try:
        raw=sys.stdin.read(65537)
        if len(raw)>65536: raise ValueError('input too large')
        reason=check(json.loads(raw))
    except (ValueError,TypeError,AttributeError): reason='Invalid or oversized guard event'
    if reason: print(reason,file=sys.stderr);sys.exit(2)
