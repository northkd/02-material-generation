"""
Toy Benchmark for Ensemble-Feedback Correlated Disorder Generation
System: 4x4 periodic square lattice (N=16 sites, exactly 8 A and 8 B atoms)
State space: 16 choose 8 = 12,870 exact integer microstates.
"""

import itertools
import time
import numpy as np
from scipy.optimize import minimize

# Set random seed for reproducibility
np.random.seed(2026)

# 1. System Geometry Setup (4x4 periodic square lattice)
L = 4
N = L * L
coords = np.array([[x, y] for x in range(L) for y in range(L)])

A_nn = np.zeros((N, N), dtype=float)   # Nearest neighbor adjacency
A_nnn = np.zeros((N, N), dtype=float)  # Next-nearest neighbor adjacency

for i in range(N):
    for j in range(N):
        dx = min(abs(coords[i, 0] - coords[j, 0]), L - abs(coords[i, 0] - coords[j, 0]))
        dy = min(abs(coords[i, 1] - coords[j, 1]), L - abs(coords[i, 1] - coords[j, 1]))
        r2 = dx**2 + dy**2
        if r2 == 1:
            A_nn[i, j] = 1.0
        elif r2 == 2:
            A_nnn[i, j] = 1.0

# Coordination numbers (each site has 4 NN, 4 NNN in 4x4 PBC)
z1, z2 = 4.0, 4.0

def calc_c1(sigma):
    """Nearest-neighbor correlation C1 in [-1.0, +0.5]"""
    return float(np.sum((sigma @ A_nn) * sigma) / (z1 * N))

def calc_c2(sigma):
    """Next-nearest-neighbor correlation C2"""
    return float(np.sum((sigma @ A_nnn) * sigma) / (z2 * N))

# 2. Enumerate all 12,870 exact integer configurations
print("[-] Enumerating full state space (16 choose 8)...")
t0 = time.time()
all_comb = list(itertools.combinations(range(N), N // 2))
all_sigmas = np.ones((len(all_comb), N), dtype=float)
for idx, comb in enumerate(all_comb):
    all_sigmas[idx, list(comb)] = -1.0

all_c1 = np.sum((all_sigmas @ A_nn) * all_sigmas, axis=1) / (z1 * N)
all_c2 = np.sum((all_sigmas @ A_nnn) * all_sigmas, axis=1) / (z2 * N)
print(f"    Done: {len(all_comb)} microstates generated in {time.time()-t0:.3f}s.")

# 3. Define Physical Ground Truth (True Finite-T Boltzmann Ensemble)
# True Hamiltonian: H = - (J1 * C1 + J2 * C2) with J1 = -2.0, J2 = 0.5, beta = 2.45
# Represents a real solid electrolyte system with strong local hetero-coordination
J1, J2 = -2.0, 0.5
beta = 2.45
energies_true = - (J1 * all_c1 + J2 * all_c2)
weights_true = np.exp(- beta * (energies_true - energies_true.min()))
weights_true /= weights_true.sum()

target_c1 = float(np.sum(weights_true * all_c1))   # Target ~ -0.3000
true_c2 = float(np.sum(weights_true * all_c2))     # True unobserved C2
true_entropy = float(- np.sum(weights_true * np.log(weights_true + 1e-15)))

print(f"\n[+] Experimental Target (from true physical thermal state):")
print(f"    Observed Macro Target  C1* = {target_c1:+.4f}")
print(f"    Unobserved True Macro  C2* = {true_c2:+.4f}")
print(f"    True Microstate Entropy S* = {true_entropy:.4f}")

# Check if any single configuration exactly equals target_c1
closest_single_idx = np.argmin(np.abs(all_c1 - target_c1))
closest_single_c1 = all_c1[closest_single_idx]
print(f"    Closest single discrete integer configuration: C1 = {closest_single_c1:+.4f} (Error = {abs(closest_single_c1 - target_c1):.4f})")
print(f"    -> Mathematically impossible for any single integer structure to match the experimental target!")

# 4. Solvers & Algorithms

def solve_maxent_weights(c1_vals, target, reg=1e-3):
    """
    Maximum Entropy Reweighting:
    Find weights w >= 0, sum(w) = 1 to match sum(w * c1) = target,
    while maximizing entropy S(w) = - sum w log w.
    """
    K = len(c1_vals)
    if K == 1:
        return np.array([1.0])
    
    def obj(w):
        res = np.sum(w * c1_vals) - target
        entropy_pen = np.sum(w * np.log(w + 1e-12))
        return res**2 + reg * entropy_pen

    w0 = np.ones(K) / K
    bnds = [(0.0, 1.0) for _ in range(K)]
    cons = ({'type': 'eq', 'fun': lambda w: np.sum(w) - 1.0})
    res = minimize(obj, w0, method='SLSQP', bounds=bnds, constraints=cons, options={'maxiter': 200, 'ftol': 1e-7})
    w = np.clip(res.x, 0.0, 1.0)
    if w.sum() > 0:
        w /= w.sum()
    else:
        w = np.ones(K) / K
    return w

def run_single_structure():
    """Method 1: Single Structure Optimizer / Standard Conditional Generation"""
    idx = np.argmin(np.abs(all_c1 - target_c1))
    sigma = all_sigmas[idx]
    c1 = calc_c1(sigma)
    c2 = calc_c2(sigma)
    err_c1 = abs(c1 - target_c1)
    err_c2 = abs(c2 - true_c2)
    return {
        'err_c1': err_c1,
        'err_c2': err_c2,
        'n_eff': 1.0,
        'n_modes': 1,
        'pool_size': 1,
    }

def run_random_maxent(K=8, seed=None):
    """Method 2: Random Draw + Maximum Entropy Reweighting (Traditional Ensemble Refinement)"""
    rng = np.random.RandomState(seed)
    chosen_indices = rng.choice(len(all_comb), size=K, replace=False)
    pool_sigmas = all_sigmas[chosen_indices]
    pool_c1 = all_c1[chosen_indices]
    pool_c2 = all_c2[chosen_indices]

    w = solve_maxent_weights(pool_c1, target_c1)
    ens_c1 = float(np.sum(w * pool_c1))
    ens_c2 = float(np.sum(w * pool_c2))
    err_c1 = abs(ens_c1 - target_c1)
    err_c2 = abs(ens_c2 - true_c2)
    n_eff = float(1.0 / np.sum(w**2))
    n_modes = int(np.sum(w > 0.05))

    return {
        'err_c1': err_c1,
        'err_c2': err_c2,
        'n_eff': n_eff,
        'n_modes': n_modes,
        'pool_size': K,
    }

def run_mcmc_kawasaki(steps=200, seed=None):
    """Method 3: Local Kawasaki MCMC Exchange Chain targeting constraint"""
    rng = np.random.RandomState(seed)
    idx0 = rng.choice(len(all_comb))
    curr_sigma = all_sigmas[idx0].copy()
    curr_c1 = calc_c1(curr_sigma)
    
    chain_sigmas = [curr_sigma.copy()]
    chain_c1 = [curr_c1]

    T_mcmc = 0.005
    for _ in range(steps):
        pos_A = np.where(curr_sigma == 1.0)[0]
        pos_B = np.where(curr_sigma == -1.0)[0]
        i = rng.choice(pos_A)
        j = rng.choice(pos_B)

        prop_sigma = curr_sigma.copy()
        prop_sigma[i] = -1.0
        prop_sigma[j] = 1.0
        prop_c1 = calc_c1(prop_sigma)

        delta_loss = (prop_c1 - target_c1)**2 - (curr_c1 - target_c1)**2
        if delta_loss < 0 or rng.rand() < np.exp(- delta_loss / T_mcmc):
            curr_sigma = prop_sigma
            curr_c1 = prop_c1
        
        chain_sigmas.append(curr_sigma.copy())
        chain_c1.append(curr_c1)

    sample_sigmas = chain_sigmas[-32::4]
    sample_c1 = np.array([calc_c1(s) for s in sample_sigmas])
    sample_c2 = np.array([calc_c2(s) for s in sample_sigmas])
    w = np.ones(len(sample_sigmas)) / len(sample_sigmas)
    
    ens_c1 = float(np.mean(sample_c1))
    ens_c2 = float(np.mean(sample_c2))
    err_c1 = abs(ens_c1 - target_c1)
    err_c2 = abs(ens_c2 - true_c2)
    unique_cfgs = len(np.unique([tuple(s) for s in sample_sigmas], axis=0))

    return {
        'err_c1': err_c1,
        'err_c2': err_c2,
        'n_eff': float(unique_cfgs),
        'n_modes': unique_cfgs,
        'pool_size': len(sample_sigmas),
    }

def run_ensemble_feedback_generation(max_rounds=6, seed=None):
    """
    Method 4: Proposed Ensemble-Feedback Driven Generation Algorithm
    Closed-loop mechanism:
    1. Initialize with K0=2 random structures.
    2. Compute ensemble residual: R_t = target_c1 - E[C1].
    3. Residual R_t guides the generator: proposes a new integer structure
       biased in the direction of R_t to compensate the missing mode.
    4. Dynamically update ensemble and weights.
    """
    rng = np.random.RandomState(seed)
    init_indices = list(rng.choice(len(all_comb), size=2, replace=False))
    pool_sigmas = [all_sigmas[idx].copy() for idx in init_indices]
    pool_c1 = [all_c1[idx] for idx in init_indices]

    for round_t in range(max_rounds):
        w = solve_maxent_weights(np.array(pool_c1), target_c1)
        current_mean_c1 = float(np.sum(w * np.array(pool_c1)))
        residual = target_c1 - current_mean_c1

        if abs(residual) < 1e-4:
            break

        bias_direction = np.sign(residual)
        cand_sigma = all_sigmas[rng.choice(len(all_comb))].copy()
        
        # Guided proposal biased towards residual
        for _ in range(15):
            pos_A = np.where(cand_sigma == 1.0)[0]
            pos_B = np.where(cand_sigma == -1.0)[0]
            i = rng.choice(pos_A)
            j = rng.choice(pos_B)
            test_sigma = cand_sigma.copy()
            test_sigma[i] = -1.0
            test_sigma[j] = 1.0
            dc1 = calc_c1(test_sigma) - calc_c1(cand_sigma)
            if dc1 * bias_direction > 0 or rng.rand() < 0.15:
                cand_sigma = test_sigma

        pool_sigmas.append(cand_sigma)
        pool_c1.append(calc_c1(cand_sigma))

    final_c1_arr = np.array(pool_c1)
    final_c2_arr = np.array([calc_c2(s) for s in pool_sigmas])
    w = solve_maxent_weights(final_c1_arr, target_c1)
    ens_c1 = float(np.sum(w * final_c1_arr))
    ens_c2 = float(np.sum(w * final_c2_arr))
    err_c1 = abs(ens_c1 - target_c1)
    err_c2 = abs(ens_c2 - true_c2)
    n_eff = float(1.0 / np.sum(w**2))
    n_modes = int(np.sum(w > 0.05))

    return {
        'err_c1': err_c1,
        'err_c2': err_c2,
        'n_eff': n_eff,
        'n_modes': n_modes,
        'pool_size': len(pool_sigmas),
    }

# 5. Run Statistical Comparison across 20 independent trials
N_TRIALS = 20
print(f"\n[-] Running {N_TRIALS} independent trials for each method...")

results_single = run_single_structure()

results_random = []
results_mcmc = []
results_feedback = []

for trial in range(N_TRIALS):
    seed = 1000 + trial
    results_random.append(run_random_maxent(K=8, seed=seed))
    results_mcmc.append(run_mcmc_kawasaki(steps=150, seed=seed))
    results_feedback.append(run_ensemble_feedback_generation(max_rounds=6, seed=seed))

def summarize(res_list):
    err_c1 = [r['err_c1'] for r in res_list]
    err_c2 = [r['err_c2'] for r in res_list]
    n_eff = [r['n_eff'] for r in res_list]
    n_modes = [r['n_modes'] for r in res_list]
    pool = [r['pool_size'] for r in res_list]
    return {
        'err_c1_mean': np.mean(err_c1), 'err_c1_std': np.std(err_c1),
        'err_c2_mean': np.mean(err_c2), 'err_c2_std': np.std(err_c2),
        'n_eff_mean': np.mean(n_eff), 'n_eff_std': np.std(n_eff),
        'n_modes_mean': np.mean(n_modes),
        'pool_mean': np.mean(pool)
    }

s_random = summarize(results_random)
s_mcmc = summarize(results_mcmc)
s_feedback = summarize(results_feedback)

print("\n" + "="*85)
print(f"{'Method':<32} | {'|C1 - C1*|':<15} | {'|C2 - C2*| (Unobs)':<18} | {'N_eff':<10} | {'Modes'}")
print("="*85)
print(f"{'1. Single Structure Optimizer':<32} | {results_single['err_c1']:<15.4f} | {results_single['err_c2']:<18.4f} | {results_single['n_eff']:<10.1f} | {results_single['n_modes']}")
print(f"{'2. Random Draw + MaxEnt Reweight':<32} | {s_random['err_c1_mean']:.4f} +- {s_random['err_c1_std']:.4f} | {s_random['err_c2_mean']:.4f} +- {s_random['err_c2_std']:.4f}  | {s_random['n_eff_mean']:<4.2f}+-{s_random['n_eff_std']:<4.2f} | {s_random['n_modes_mean']:.1f}")
print(f"{'3. Local Kawasaki MCMC Chain':<32} | {s_mcmc['err_c1_mean']:.4f} +- {s_mcmc['err_c1_std']:.4f} | {s_mcmc['err_c2_mean']:.4f} +- {s_mcmc['err_c2_std']:.4f}  | {s_mcmc['n_eff_mean']:<4.2f}+-{s_mcmc['n_eff_std']:<4.2f} | {s_mcmc['n_modes_mean']:.1f}")
print(f"{'4. Ensemble-Feedback Generation':<32} | {s_feedback['err_c1_mean']:.4f} +- {s_feedback['err_c1_std']:.4f} | {s_feedback['err_c2_mean']:.4f} +- {s_feedback['err_c2_std']:.4f}  | {s_feedback['n_eff_mean']:<4.2f}+-{s_feedback['n_eff_std']:<4.2f} | {s_feedback['n_modes_mean']:.1f}")
print("="*85)
