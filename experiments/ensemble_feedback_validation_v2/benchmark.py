"""Finite-state, equal-oracle-budget test of ensemble-feedback proposal search.

This is an algorithm prototype, not a trained crystal model or material experiment.
The evaluator enumerates truth; proposal methods only see an on-demand oracle.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import itertools
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp

METHODS = ('uniform', 'adaptive_swap', 'adaptive_block', 'feedback_swap', 'feedback_block')
CASES = (
    dict(name='2d_original', shape=[4,4], n_a=8, prior_c2=1.225, truth_tilt=-4.9, sigma=.02),
    dict(name='2d_strong_order', shape=[4,4], n_a=8, prior_c2=1.225, truth_tilt=-9., sigma=.02),
    dict(name='2d_competing', shape=[4,4], n_a=8, prior_c2=-3., truth_tilt=-7., sigma=.02),
    dict(name='2d_other_composition', shape=[4,4], n_a=6, prior_c2=1.225, truth_tilt=-6., sigma=.02),
    dict(name='3d_order', shape=[2,3,3], n_a=9, prior_c2=1.225, truth_tilt=-8., sigma=.02),
    dict(name='3d_tolerant', shape=[2,3,3], n_a=9, prior_c2=1.225, truth_tilt=-8., sigma=.08),
)

class Geometry:
    def __init__(self, shape):
        self.shape = tuple(shape)
        self.n = int(np.prod(shape))
        nn, diag, plaquettes = [], [], []
        for coordinate in itertools.product(*(range(s) for s in shape)):
            x = np.array(coordinate)
            def site(y):
                return int(np.ravel_multi_index(tuple(y % shape), shape))
            i = site(x)
            for a in range(len(shape)):
                ea = np.eye(len(shape), dtype=int)[a]
                nn.append((i, site(x+ea)))
                for b in range(a+1, len(shape)):
                    eb = np.eye(len(shape), dtype=int)[b]
                    diag.extend(((i,site(x+ea+eb)), (i,site(x+ea-eb))))
                    plaquettes.append((i,site(x+ea),site(x+ea+eb),site(x+eb)))
        # Periodic bonds retain multiplicity on dimensions of length two.
        self.nn = np.array(nn)
        self.diag = np.array(diag)
        self.plaquettes = np.array(plaquettes)
        self.bits = 1 << np.arange(self.n, dtype=np.int64)

    def features(self, states):
        s = np.atleast_2d(states)
        c1 = np.mean(s[:,self.nn[:,0]] * s[:,self.nn[:,1]], axis=1)
        c2 = np.mean(s[:,self.diag[:,0]] * s[:,self.diag[:,1]], axis=1)
        c3 = np.mean(np.prod(s[:,self.plaquettes], axis=2), axis=1)
        return np.column_stack((c1,c2,c3))

    def code(self, state):
        return int((state > 0) @ self.bits)


def fit_weights(obs, log_prior, target, sigma):
    """Minimize KL(w || prior restricted to unique pool) + mean-residual^2/(2 sigma^2).

    The unique solution has w proportional to prior * exp(lambda * obs),
    lambda=(target-E_w[obs])/sigma^2. Prior normalization is immaterial.
    """
    obs, log_prior = np.asarray(obs), np.asarray(log_prior)
    def weights(lam):
        logw = log_prior + lam * obs
        return np.exp(logw-logsumexp(logw))
    def equation(lam):
        return float(weights(lam) @ obs + sigma*sigma*lam-target)
    bound = (1+abs(target))/(sigma*sigma)+1
    lam = brentq(equation, -bound, bound, xtol=1e-10)
    return weights(lam), float(lam)


class Oracle:
    """Only composition, observation and prior energy are available to a method."""
    def __init__(self, geometry, n_a, prior_c2, target, sigma, budget):
        self.geometry, self.n_a = geometry, n_a
        self.prior_c2, self.target, self.sigma = prior_c2, target, sigma
        self.budget, self.calls = budget, 0
        self.pool = {}  # One entry per distinct labeled microstate; no multiplicity bonus.

    def evaluate(self, state):
        if self.calls >= self.budget:
            raise RuntimeError('Oracle budget exhausted')
        if len(state) != self.geometry.n or np.count_nonzero(state > 0) != self.n_a:
            raise ValueError('Composition violation')
        if not np.all(np.isin(state, (-1,1))):
            raise ValueError('Not an integer occupancy state')
        self.calls += 1  # Repeated and rejected proposals are charged too.
        c1,c2,_ = self.geometry.features(state)[0]
        value = (float(c1),float(self.prior_c2*c2))
        self.pool[self.geometry.code(state)] = value
        return value

    def fitted(self):
        codes = np.array(list(self.pool), dtype=np.int64)
        values = np.array(list(self.pool.values()))
        weights, lam = fit_weights(values[:,0],values[:,1],self.target,self.sigma)
        return codes,weights,lam


def random_state(rng, n, n_a):
    state = -np.ones(n, dtype=np.int8)
    state[rng.choice(n,n_a,replace=False)] = 1
    return state


def propose(rng, state, block):
    proposal = state.copy()
    a,b = np.flatnonzero(state > 0),np.flatnonzero(state < 0)
    k = int(rng.integers(1,min(3,len(a),len(b))+1)) if block else 1
    proposal[rng.choice(a,k,replace=False)] = -1
    proposal[rng.choice(b,k,replace=False)] = 1
    return proposal


def sample(method, oracle, seed, budgets, batch=64):
    """All methods return pools of queried states and use the same final weight fitter.

    Adaptive baselines use MH moves under the current mean-constraint dual tilt.
    Feedback prototypes greedily improve that tilted score with 15% exploration.
    Every nonuniform method restarts from a charged uniform draw each batch.
    Blocks exchange 1--3 A/B pairs, retaining exact composition.
    """
    rng = np.random.default_rng(seed)
    current = None
    current_value = None
    lam = 0.
    checkpoints = []
    t0 = time.perf_counter()
    snapshot_seconds = 0.
    for step in range(1,max(budgets)+1):
        if method == 'uniform' or current is None or (step-1) % batch == 0:
            if oracle.pool and method != 'uniform':
                _,_,lam = oracle.fitted()
            current = random_state(rng,oracle.geometry.n,oracle.n_a)
            current_value = oracle.evaluate(current)
        else:
            candidate = propose(rng,current,method.endswith('block'))
            value = oracle.evaluate(candidate)
            delta = value[1]-current_value[1]+lam*(value[0]-current_value[0])
            u = rng.random()
            accept = (np.log(u) < min(0.,delta)) if method.startswith('adaptive') else (delta >= 0 or u < .15)
            if accept:
                current, current_value = candidate, value
        if step in budgets:
            # A required final weight fit is included in that checkpoint's time.
            start = time.perf_counter()
            codes,w,last_lam = oracle.fitted()
            finish = time.perf_counter()
            checkpoints.append(dict(budget=step,codes=codes,weights=w,dual=last_lam,
                                    seconds=finish-t0-snapshot_seconds))
            snapshot_seconds += finish-start
    assert oracle.calls == max(budgets)
    return checkpoints


def enumerate_reference(case):
    geo=Geometry(case['shape'])
    combinations=list(itertools.combinations(range(geo.n),case['n_a']))
    states=-np.ones((len(combinations),geo.n),dtype=np.int8)
    for i,positions in enumerate(combinations):
        states[i,list(positions)]=1
    features=geo.features(states)
    lp=case['prior_c2']*features[:,1]
    true_logp=lp+case['truth_tilt']*features[:,0]
    truth=np.exp(true_logp-logsumexp(true_logp))
    target=float(truth @ features[:,0])
    posterior,dual=fit_weights(features[:,0],lp,target,case['sigma'])
    codes=(states > 0) @ geo.bits
    lookup=np.full(1 << geo.n,-1,dtype=np.int64)
    lookup[codes]=np.arange(len(states))
    # Correlation classes are explicitly NOT called physical phases/modes.
    class_values=np.round(features*np.array([len(geo.nn),len(geo.diag),len(geo.plaquettes)])).astype(int)
    _,classes=np.unique(class_values,axis=0,return_inverse=True)
    class_p=np.bincount(classes,weights=posterior)
    return dict(geometry=geo,features=features,codes=codes,lookup=lookup,posterior=posterior,
                truth=truth,target=target,dual=dual,classes=classes,class_p=class_p)


def evaluate(checkpoint, ref):
    idx=ref['lookup'][checkpoint['codes']]
    assert np.all(idx >= 0)
    w=checkpoint['weights']; p=ref['posterior']; f=ref['features']
    qclass=np.bincount(ref['classes'][idx],weights=w,minlength=len(ref['class_p']))
    pclass=ref['class_p'];m=.5*(qclass+pclass)
    def entropy_term(a,b):
        positive=a > 0
        return float(np.sum(a[positive]*np.log(a[positive]/b[positive])))
    support_mass=float(p[idx].sum())
    qmean=w @ f[idx]
    pmean=p @ f
    return dict(unique_microstates=len(idx),effective_unique_states=float(1/(w @ w)),
                support_probability=support_mass,observed_error=abs(float(qmean[0]-ref['target'])),
                posterior_c1_error=abs(float(qmean[0]-pmean[0])),
                heldout_plaquette_error=abs(float(qmean[2]-pmean[2])),
                physical_truth_plaquette_error=abs(float(qmean[2]-(ref['truth'] @ f[:,2]))),
                microstate_tv=float(.5*(np.abs(w-p[idx]).sum()+1-support_mass)),
                correlation_class_js=.5*(entropy_term(qclass,m)+entropy_term(pclass,m)),
                correlation_class_coverage=float(pclass[qclass > 0].sum()))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--seeds',type=int,default=20)
    parser.add_argument('--seed-start',type=int,default=82000)
    parser.add_argument('--budgets',type=int,nargs='+',default=[128,512,2048])
    parser.add_argument('--case-count',type=int,default=len(CASES))
    args=parser.parse_args()
    if args.output.exists():
        raise SystemExit('Output directory exists; choose a fresh run name')
    args.output.mkdir(parents=True)
    config=dict(cases=CASES[:args.case_count],methods=METHODS,seeds=args.seeds,seed_start=args.seed_start,
                budgets=args.budgets,batch=64,seed_schedule='same seed per case/method; paired runs, not identical proposals',
                primary_metrics=['microstate_tv','correlation_class_js','heldout_plaquette_error'],
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (args.output/'config.json').write_text(json.dumps(config,indent=2)+'\n')
    rows=[];pools={};reference_info=[]
    for case in CASES[:args.case_count]:
        ref=enumerate_reference(case)
        reference_info.append(dict(**case,state_count=len(ref['posterior']),target=ref['target'],
                                   posterior_dual=ref['dual'],posterior_mean=(ref['posterior']@ref['features']).tolist(),
                                   physical_truth_mean=(ref['truth']@ref['features']).tolist()))
        for method in METHODS:
            for seed in range(args.seed_start,args.seed_start+args.seeds):
                oracle=Oracle(ref['geometry'],case['n_a'],case['prior_c2'],ref['target'],case['sigma'],max(args.budgets))
                checkpoints=sample(method,oracle,seed,args.budgets)
                for ck in checkpoints:
                    row=dict(case=case['name'],method=method,seed=seed,budget=ck['budget'],
                             seconds=ck['seconds'],dual=ck['dual'],**evaluate(ck,ref))
                    rows.append(row)
                    key=f"{case['name']}__{method}__{seed}__{ck['budget']}"
                    pools[key+'__codes']=ck['codes'];pools[key+'__weights']=ck['weights']
            print(json.dumps(dict(case=case['name'],method=method,completed_seeds=args.seeds)),flush=True)
    with (args.output/'raw.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    np.savez_compressed(args.output/'pools.npz',**pools)
    (args.output/'references.json').write_text(json.dumps(reference_info,indent=2)+'\n')
    print(json.dumps(dict(done=True,rows=len(rows),output=str(args.output))),flush=True)

if __name__ == '__main__':
    main()
