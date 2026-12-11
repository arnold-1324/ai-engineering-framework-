"""Compare paired provider usage records; never call a paid API automatically."""
import argparse,json,statistics
from pathlib import Path

def compare(records):
    savings=[]; regression=[]; seen=set()
    if not records: raise ValueError('No paired observations')
    for r in records:
        key=(r['task'],r['model'],r['trial'])
        if key in seen:raise ValueError('duplicate pair')
        seen.add(key); b,o=r['baseline'],r['optimized']
        def tokens(x):
            if x.get('usage_scope')!='all_agents' or not isinstance(x['input_tokens'],int) or not isinstance(x['output_tokens'],int) or min(x['input_tokens'],x['output_tokens'])<0:raise ValueError('invalid or incomplete usage')
            return x['input_tokens']+x['output_tokens']
        bt,ot=tokens(b),tokens(o)
        if bt<=0:raise ValueError('baseline tokens must be positive')
        savings.append(100*(bt-ot)/bt)
        if not o['passed'] or o['correctness']<b['correctness']:regression.append(r['task'])
    return {'pairs':len(records),'median_savings_percent':statistics.median(savings),'regressions':regression,'target_met':statistics.median(savings)>=30 and not regression}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('records',type=Path);a=p.parse_args();print(json.dumps(compare(json.loads(a.records.read_text())),indent=2))
