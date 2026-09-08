import argparse,csv,json
from collections import defaultdict
from pathlib import Path
import numpy as np

METRICS=['observed_error','microstate_tv','correlation_class_js','heldout_plaquette_error',
         'support_probability','effective_unique_states','seconds']

def main():
    parser=argparse.ArgumentParser();parser.add_argument('run',type=Path);args=parser.parse_args()
    with (args.run/'raw.csv').open() as stream:
        rows=list(csv.DictReader(stream))
    grouped=defaultdict(list)
    for r in rows:
        grouped[(r['case'],r['method'],int(r['budget']))].append(r)
    summary=[]
    for (case,method,budget),group in sorted(grouped.items()):
        out=dict(case=case,method=method,budget=budget,seeds=len(group))
        for metric in METRICS:
            values=np.array([float(r[metric]) for r in group])
            out[metric+'_mean']=float(values.mean());out[metric+'_std']=float(values.std(ddof=1))
        summary.append(out)
    with (args.run/'summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)
    budget=max(int(r['budget']) for r in rows)
    at_end=[r for r in rows if int(r['budget'])==budget]
    methods=sorted({r['method'] for r in at_end});cases=sorted({r['case'] for r in rows})
    seeds=sorted({int(r['seed']) for r in rows})
    lookup={(r['case'],r['method'],int(r['seed'])):r for r in at_end}
    aggregate={m:{metric:float(np.mean([float(r[metric]) for r in at_end if r['method']==m])) for metric in METRICS} for m in methods}
    rng=np.random.default_rng(82461);boot_idx=rng.integers(0,len(seeds),size=(10000,len(seeds)))
    comparisons=[]
    for proposed,baseline in [('feedback_swap','adaptive_swap'),('feedback_block','adaptive_block')]:
        for metric in METRICS:
            diffs=np.array([[float(lookup[(case,proposed,seed)][metric])-float(lookup[(case,baseline,seed)][metric]) for case in cases] for seed in seeds])
            by_seed=diffs.mean(axis=1);boot=by_seed[boot_idx].mean(axis=1)
            base=aggregate[baseline][metric]
            comparisons.append(dict(proposed=proposed,baseline=baseline,metric=metric,mean_difference=float(by_seed.mean()),
                                    ci95=np.quantile(boot,[.025,.975]).tolist(),
                                    relative_difference=float(by_seed.mean()/base) if base else None,
                                    case_mean_differences={case:float(diffs[:,i].mean()) for i,case in enumerate(cases)}))
    result=dict(rows=len(rows),cases=cases,seeds=len(seeds),endpoint_budget=budget,aggregate=aggregate,paired_comparisons=comparisons,
                ci_scope='Descriptive paired bootstrap over seeds shared across all finite cases; no generalization to real materials or multiple-testing-adjusted discovery claim.')
    (args.run/'analysis.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
