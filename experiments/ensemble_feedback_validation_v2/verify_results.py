import argparse,csv,hashlib,json
from pathlib import Path
import numpy as np
import benchmark as b

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('run',nargs='?',type=Path,default=root/'results'/'confirmatory')
run=parser.parse_args().run
config=json.loads((run/'config.json').read_text())
assert config['source_sha256']==hashlib.sha256((root/'benchmark.py').read_bytes()).hexdigest()
with (run/'raw.csv').open() as stream:rows=list(csv.DictReader(stream))
expected=len(config['cases'])*len(config['methods'])*config['seeds']*len(config['budgets'])
assert len(rows)==expected
keys={(r['case'],r['method'],int(r['seed']),int(r['budget'])) for r in rows}
assert len(keys)==expected
for case in config['cases']:
    for method in config['methods']:
        for seed in range(config['seed_start'],config['seed_start']+config['seeds']):
            for budget in config['budgets']:
                assert (case['name'],method,seed,budget) in keys
with np.load(run/'pools.npz') as archive:
    assert len(archive.files)==2*expected
    for case in config['cases']:
        ref=b.enumerate_reference(case)
        for row in [r for r in rows if r['case']==case['name']]:
            prefix=f"{row['case']}__{row['method']}__{row['seed']}__{row['budget']}"
            codes=archive[prefix+'__codes'];w=archive[prefix+'__weights']
            assert len(codes)==len(set(codes))<=int(row['budget'])
            assert all(int(code).bit_count()==case['n_a'] for code in codes)
            assert np.all(w>=0) and np.all(np.isfinite(w)) and abs(w.sum()-1)<1e-10
            scores=b.evaluate(dict(codes=codes,weights=w),ref)
            for key,value in scores.items():assert np.isclose(value,float(row[key]),atol=1e-12), (prefix,key)
            assert float(row['seconds'])>0
result=dict(status='PASS',verified_rows=expected,verified_output_pools=expected,
            checks=['source/config consistency','complete case-method-seed-budget grid','integer composition',
                    'no duplicate diversity credit','normalized weights','CSV matches stored structures and weights'],
            scope='Artifact and protocol integrity checks; not an independent external scientific review.')
(run/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
