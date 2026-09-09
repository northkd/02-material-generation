"""Exact, deterministic audit of count-conserving ensemble proposals.

This is an evaluator, NOT a scalable production sampler or a material benchmark.
Full-state tables and transition matrices are used only to establish reference
laws and audit kernels. No stochastic draws or training are performed.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools as it
import json
import platform
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.special import expit, gammaln, logsumexp

N, N_A, K = 6, 3, 2
Y, SIGMA, EPSILON = -0.2, 0.25, 0.1


def probabilities(log_weights: np.ndarray) -> np.ndarray:
    return np.exp(log_weights - logsumexp(log_weights))


def states_and_features():
    states = -np.ones((20, N), dtype=np.int8)
    for row, positions in enumerate(it.combinations(range(N), N_A)):
        states[row, list(positions)] = 1
    f = np.mean(states * np.roll(states, 1, axis=1), axis=1)
    c2 = np.mean(states * np.roll(states, 2, axis=1), axis=1)
    log_prior = 1.2 * c2
    # Independent held-out mean: E[f^2] is not determined by E[f].
    heldout = f**2
    return states, f, log_prior, heldout


def make_moves():
    # Labels, not unique endpoints. Multiple labels can have the same endpoint.
    singles = [((r, a, b),) for r in range(K)
               for a, b in it.combinations(range(N), 2)]
    within = [((r, j, (j + 1) % N), (r, (j + 2) % N, (j + 3) % N))
              for r in range(K) for j in range(N)]
    cross = [((0, j, (j + 1) % N), (1, j, (j + 1) % N))
             for j in range(N)]
    return singles, singles + within + cross


def endpoint_table(states, ensembles, moves):
    lookup = {tuple(s): i for i, s in enumerate(states)}
    e_lookup = {tuple(e): i for i, e in enumerate(ensembles)}
    dest = np.empty((len(ensembles), len(moves)), dtype=int)
    for e_id, ensemble in enumerate(ensembles):
        for m_id, move in enumerate(moves):
            updated = states[ensemble].copy()
            for r, a, b in move:
                updated[r, a], updated[r, b] = updated[r, b], updated[r, a]
            assert np.all(np.sum(updated > 0, axis=1) == N_A)
            dest[e_id, m_id] = e_lookup[tuple(lookup[tuple(s)] for s in updated)]
    for m in range(len(moves)):
        assert np.array_equal(dest[dest[:, m], m], np.arange(len(ensembles)))
    return dest


def labelled_kernel(dest, energy, prior_energy, means, rho=1.0, informed=True,
                    wrong=None):
    """Auxiliary-label MH; accumulate labelled flux, not an invented marginal Q."""
    count, labels = dest.shape
    dmean = means[dest] - means[:, None]
    dsum = K * dmean
    residual = means - Y
    surrogate_delta = (rho * (prior_energy[dest] - prior_energy[:, None])
                       + residual[:, None] * dsum / SIGMA**2
                       + dsum**2 / (2 * K * SIGMA**2))
    weights = expit(-surrogate_delta) if informed else np.ones_like(dsum)
    proposals = weights / weights.sum(axis=1, keepdims=True)
    P = np.zeros((count, count))
    for e in range(count):
        for m, new in enumerate(dest[e]):
            if wrong == 'omit_ratio':
                log_ratio = 0.0
            elif wrong == 'stale_residual':
                # Intentionally WRONG: reverse proposals evaluated with r(E), not r(E').
                reverse_dsum = K * (means[dest[new]] - means[new])
                reverse_delta = (rho * (prior_energy[dest[new]] - prior_energy[new])
                                 + residual[e] * reverse_dsum / SIGMA**2
                                 + reverse_dsum**2 / (2 * K * SIGMA**2))
                reverse_weights = expit(-reverse_delta)
                reverse_q = reverse_weights[m] / reverse_weights.sum()
                log_ratio = np.log(reverse_q) - np.log(proposals[e, m])
            else:
                log_ratio = np.log(proposals[new, m]) - np.log(proposals[e, m])
            acceptance = np.exp(min(0.0, energy[e] - energy[new] + log_ratio))
            mass = proposals[e, m] * acceptance
            P[e, new] += mass
            P[e, e] += proposals[e, m] - mass
    return P, proposals


def gibbs_four(states, ensembles, energy):
    """Random-scan exact conditional on four consecutive sites of one replica."""
    P = np.zeros((len(ensembles), len(ensembles)))
    lookup = {tuple(e): i for i, e in enumerate(ensembles)}
    candidate_counts = np.zeros(len(ensembles))
    for e_id, e in enumerate(ensembles):
        for r in range(K):
            for start in range(N):
                block = {(start + j) % N for j in range(4)}
                outside = [j for j in range(N) if j not in block]
                allowed = np.flatnonzero(np.all(states[:, outside] == states[e[r], outside], axis=1))
                targets = []
                for x in allowed:
                    new = e.copy()
                    new[r] = x
                    targets.append(lookup[tuple(new)])
                P[e_id, targets] += probabilities(-energy[targets]) / (K * N)
                candidate_counts[e_id] += len(targets) / (K * N)
    return P, candidate_counts


def cavity_power(ensembles, f, lp, inner_dest, length=3, rho=0.7):
    """Candidate B: fixed-cavity reversible inner kernel power plus endpoint MH."""
    size = len(f)
    P = np.zeros((size**2, size**2))
    lookup = {tuple(e): i for i, e in enumerate(ensembles)}
    for r in range(K):
        for other in range(size):
            cavity = f[other] / K - Y
            obs = cavity * f / SIGMA**2 + f**2 / (2 * K * SIGMA**2)
            exact_log = lp - obs
            surrogate_log = rho * lp - obs
            R = np.zeros((size, size))
            for x in range(size):
                for new in inner_dest[x]:
                    a = np.exp(min(0.0, surrogate_log[new] - surrogate_log[x]))
                    R[x, new] += a / inner_dest.shape[1]
                    R[x, x] += (1 - a) / inner_dest.shape[1]
            proposal = np.linalg.matrix_power(R, length)
            for x in range(size):
                old_e = [other, other]
                old_e[r] = x
                old_id = lookup[tuple(old_e)]
                for new in range(size):
                    new_e = old_e.copy()
                    new_e[r] = new
                    new_id = lookup[tuple(new_e)]
                    a = np.exp(min(0.0, exact_log[new] - exact_log[x]
                                   + surrogate_log[x] - surrogate_log[new]))
                    P[old_id, new_id] += proposal[x, new] * a / K
                    P[old_id, old_id] += proposal[x, new] * (1 - a) / K
    return P


def stationary(P):
    A = P.T - np.eye(len(P))
    A[-1] = 1.0
    b = np.zeros(len(P))
    b[-1] = 1.0
    result = np.linalg.solve(A, b)
    assert result.min() > -1e-12
    return result / result.sum()


def metrics(P, pi, observables, correct):
    stat = stationary(P)
    flow = pi[:, None] * P
    out = {
        'row_sum_max_error': float(np.max(np.abs(P.sum(axis=1) - 1))),
        'min_transition_probability': float(P.min()),
        'detailed_balance_max_error': float(np.max(np.abs(flow - flow.T))),
        'target_one_step_tv_error': float(np.abs(pi @ P - pi).sum() / 2),
        'stationary_joint_tv_to_target': float(np.abs(stat - pi).sum() / 2),
        'state_change_probability_at_target': float(1 - pi @ np.diag(P)),
        'heldout_stationary_error_to_target': float(abs((stat-pi) @ observables['heldout'])),
    }
    # Exact finite-time law from a uniform INITIAL distribution, not pool reweighting.
    pt = np.full(len(P), 1 / len(P))
    finite_time = {}
    for step in range(1, 101):
        pt = pt @ P
        if step in (10, 30, 100):
            finite_time[str(step)] = float(np.abs(pt - pi).sum() / 2)
    out['finite_time_joint_tv_uniform_start'] = finite_time
    if correct:
        assert out['row_sum_max_error'] < 1e-12
        assert out['detailed_balance_max_error'] < 1e-12
        assert out['stationary_joint_tv_to_target'] < 1e-10
        sym = np.sqrt(pi[:, None] / pi[None, :]) * P
        values = np.linalg.eigvalsh((sym + sym.T) / 2)
        out['spectral_gap'] = float(1 - values[-2])
        centered = np.column_stack([g - pi @ g for g in observables.values()])
        solution = np.linalg.solve(np.eye(len(P)) - P + np.tile(pi, (len(P), 1)), centered)
        out['asymptotic_iact'] = {}
        for col, name in enumerate(observables):
            variance = pi @ centered[:, col]**2
            tau = 2 * (pi @ (centered[:, col] * solution[:, col])) / variance - 1
            out['asymptotic_iact'][name] = float(tau)
    return out


def replica_scaling(f, lp, q_star):
    # Exact compression by f classes: conditional p(x | f) remains p0(x | f).
    p0 = probabilities(lp)
    levels, classes = np.unique(f, return_inverse=True)
    assert len(levels) == 3
    mass = np.bincount(classes, weights=p0)
    results = []
    for replicas in (1, 2, 4, 8, 16, 32, 64, 128):
        hist = np.array([(a, b, replicas-a-b) for a in range(replicas+1)
                         for b in range(replicas-a+1)])
        mean = hist @ levels / replicas
        log_base = (gammaln(replicas+1) - gammaln(hist+1).sum(axis=1)
                    + hist @ np.log(mass))
        row = {'replicas': replicas, 'histogram_states': len(hist)}
        for name, factor in (('scaled', replicas), ('unscaled', 1)):
            probability = probabilities(log_base - factor * (mean-Y)**2 / (2*SIGMA**2))
            marginal_classes = probability @ hist / replicas
            q = marginal_classes[classes] * p0 / mass[classes]
            row[name+'_marginal_tv_to_q_star'] = float(np.abs(q-q_star).sum()/2)
            row[name+'_marginal_tv_to_prior'] = float(np.abs(q-p0).sum()/2)
        results.append(row)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit('Refusing to overwrite an existing output file.')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    states, f, lp, h = states_and_features()
    dual = brentq(lambda lam: probabilities(lp+lam*f) @ f + SIGMA**2*lam-Y, -100, 100)
    q_star = probabilities(lp+dual*f)
    ensembles = np.array(list(it.product(range(len(states)), repeat=K)))
    means = f[ensembles].mean(axis=1)
    prior_energy = -lp[ensembles].sum(axis=1)
    energy = prior_energy + K * (means-Y)**2 / (2*SIGMA**2)
    pi = probabilities(-energy)
    singles, catalogue = make_moves()
    dest_single = endpoint_table(states, ensembles, singles)
    dest_all = endpoint_table(states, ensembles, catalogue)
    base, _ = labelled_kernel(dest_single, energy, prior_energy, means, informed=False)
    kernels = {'uniform_single': base}
    proposal_costs = {}
    for name, dest, informed, rho, wrong in (
        ('uniform_catalogue', dest_all, False, 1., None),
        ('balanced_single', dest_single, True, .7, None),
        ('balanced_catalogue', dest_all, True, .7, None),
        ('balanced_exact_surrogate', dest_all, True, 1., None),
        ('WRONG_stale_residual', dest_all, True, .7, 'stale_residual'),
        ('WRONG_omit_proposal_ratio', dest_all, True, .7, 'omit_ratio'),
    ):
        kernel, _ = labelled_kernel(dest, energy, prior_energy, means, rho, informed, wrong)
        kernels[name] = EPSILON * base + (1-EPSILON) * kernel
        proposal_costs[name] = {
            'catalogue_labels': int(dest.shape[1]),
            'uncached_surrogate_delta_scores_per_informed_branch': 2*int(dest.shape[1]) if informed else 0,
            'selected_exact_configuration_evaluations_upper_bound': 2 if dest is dest_all else 1,
            'base_branch_probability': EPSILON,
        }
    kernels['conditional_four_site_Gibbs'], counts = gibbs_four(states, ensembles, energy)
    # First 15 labels edit replica zero; extract its single-configuration destinations.
    inner_dest = ensembles[dest_single[::len(states), :15], 0]
    kernels['cavity_power_L3'] = cavity_power(ensembles, f, lp, inner_dest)
    observables = {'mean_input': means, 'heldout': h[ensembles].mean(axis=1),
                   'alternating_fraction': (f[ensembles] < -0.9).mean(axis=1)}
    results = {name: metrics(P, pi, observables, not name.startswith('WRONG'))
               for name, P in kernels.items()}
    assert results['WRONG_stale_residual']['stationary_joint_tv_to_target'] > 1e-4
    assert results['WRONG_omit_proposal_ratio']['stationary_joint_tv_to_target'] > 1e-4
    # Two distinct synthetic laws with identical input mean; heldout never used in proposals.
    same_mean = []
    for gamma in (0., 2.):
        lam = brentq(lambda a: probabilities(lp+a*f+gamma*h) @ f-Y, -100, 100)
        truth = probabilities(lp+lam*f+gamma*h)
        same_mean.append({'heldout_tilt': gamma, 'observed_mean': float(truth@f),
                          'heldout_mean': float(truth@h),
                          'tv_to_q_star': float(abs(truth-q_star).sum()/2)})
    output = {
        'scope': 'Deterministic exact-kernel audit; not a production sampler speed benchmark.',
        'baseline_commit': 'f75ea4d5b0223c27be52d8aa666d0c802786f901',
        'environment': {'python': platform.python_version(), 'numpy': np.__version__,
                        'scipy': scipy.__version__, 'platform': platform.platform()},
        'random_seed': None, 'randomness': 'None: exhaustive enumeration and linear algebra.',
        'training_calls': 0, 'material_energy_queries': 0,
        'config': {'sites': N, 'n_A': N_A, 'replicas': K, 'states': len(states),
                   'joint_states': len(ensembles), 'y': Y, 'sigma': SIGMA,
                   'theta': 1., 'base_mixture': EPSILON, 'labels': len(catalogue)},
        'q_star': {'dual': dual, 'observed_mean': float(q_star@f), 'heldout_mean': float(q_star@h)},
        'kernels': results, 'replica_scaling': replica_scaling(f, lp, q_star),
        'nonidentifiability': same_mean, 'operational_cost_ledger': proposal_costs,
        'Gibbs_mean_candidate_evaluations_including_current': float(pi@counts),
        'cavity_operational_cost': {'cheap_inner_steps': 3, 'endpoint_exact_evaluations': 1},
        'cost_warning': 'Matrix-build/eigensolve time is evaluator cost, not production sampling time. '
                        'The ledger is an uncached implementation count, not measured DFT cost. '
                        'Finite-time errors are per transition, not equal wall-clock or oracle budgets.',
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'elapsed_seconds': time.perf_counter()-started,
    }
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'output': str(args.output), 'elapsed_seconds': output['elapsed_seconds'],
                      'correct_kernels': sum(not x.startswith('WRONG') for x in kernels),
                      'negative_controls': 2}, ensure_ascii=False))


if __name__ == '__main__':
    main()
