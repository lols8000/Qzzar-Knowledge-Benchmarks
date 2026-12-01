"""Independent arithmetic audit of preserved benchmark records, Python standard library."""
import argparse
import collections
import json
import math
from pathlib import Path

COUNTERS = ('input_tokens', 'cached_input_tokens', 'non_cached_input_tokens', 'output_tokens', 'total_tokens')
TIMES = ('project_setup_s','cell_setup_s','inference_and_orchestration_s','host_runner_s','external_evaluation_s')

def verify(rows, summary, manifest, failures, receipts):
    by_id={r['cell']:r for r in rows}
    assert len(by_id)==len(rows)
    assert set(by_id)==set(manifest['cells'])==set(receipts)
    assert {r['cell']:r for r in failures}=={k:r for k,r in by_id.items() if r['state']!='PASS'}
    groups=collections.defaultdict(list)
    for k,r in by_id.items():
        groups[r['tier'],r['arm']].append(r)
        m=r['metering']
        assert receipts[k]['usage']=={name:m.get(name) for name in (*COUNTERS,'complete')}
        assert m['input_tokens']-m['cached_input_tokens']==m['non_cached_input_tokens']
        if m['complete']:
            assert m['input_tokens']+m['output_tokens']==m['total_tokens']
        else:
            assert m['total_tokens'] is None
    report=[]
    assert len(groups)==len(summary['groups'])
    for g in summary['groups']:
        rs=groups.pop((g['tier'],g['arm']))
        expected=dict(cells=len(rs),first_pass=sum(r['first_pass'] for r in rs),**{'pass':sum(r['state']=='PASS' for r in rs)})
        for key in COUNTERS:
            expected[key]=sum(r['metering'][key] for r in rs) if all(r['metering']['complete'] for r in rs) else None
        for key in (*TIMES,'equivalent_cost'):
            values=list({r['project']: r[key] for r in rs}.values()) if key=='project_setup_s' else [r[key] for r in rs]
            expected[key]=sum(values) if all(v is not None for v in values) else None
        for key,val in expected.items():
            actual=g[key]
            if key in (*TIMES,'equivalent_cost') and actual is not None and val is not None:
                assert math.isclose(actual,val,rel_tol=1e-12,abs_tol=1e-9),(key,actual,val)
            else:
                assert actual==val,(key,actual,val)
        report.append(dict(tier=g['tier'],arm=g['arm'],complete=sum(r['metering']['complete'] for r in rs),**expected))
    return {'status':'PASS','cells':len(rows),'complete_receipts':sum(r['metering']['complete'] for r in rows),
            'incomplete_cells':[r['cell'] for r in rows if not r['metering']['complete']],'groups':report}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path,help='extracted evidence package')
    args=parser.parse_args()
    for p in sorted((args.root/'campanhas').iterdir()):
        def load(name):
            return json.loads((p/name).read_bytes())
        receipts={r['cell']:r for r in map(json.loads,(p/'recibos-revisados.jsonl').read_text().splitlines())}
        recorded=load('report-verification.json')
        recomputed=verify(load('cells.json'),load('summary.json'),load('campaign-manifest.json'),load('failure-diagnostics.json'),receipts)
        assert all(recorded[k]==v for k,v in recomputed.items())
        print(p.name,recomputed['status'],recomputed['cells'],recomputed['complete_receipts'])

if __name__=='__main__':
    main()
