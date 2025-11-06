"""
Verification of UMVUE for Exponential Distribution Rate Parameter
This script simulates the exponential distribution and tests different estimators
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Set random seed for reproducibility
np.random.seed(42)

# True parameter
true_lambda = 2.0

# Sample sizes to test
sample_sizes = [5, 10, 20, 50, 100]

# Number of simulations
n_simulations = 10000

print("=" * 80)
print("UMVUE for Exponential Distribution Rate Parameter λ")
print("=" * 80)
print(f"\nTrue λ = {true_lambda}")
print(f"Number of simulations = {n_simulations}\n")

# Store results
results = {
    'n': [],
    'option_a': [],
    'option_b': [],
    'option_c': [],
    'option_d': [],
    'corrected': []
}

for n in sample_sizes:
    print(f"\n{'='*80}")
    print(f"Sample size n = {n}")
    print(f"{'='*80}")
    
    # Arrays to store estimates
    estimates_a = []  # n / Σ Xᵢ
    estimates_b = []  # 1 / X̄
    estimates_c = []  # X̄ / n
    estimates_d = []  # n · X̄
    estimates_corrected = []  # (n-1) / Σ Xᵢ (true UMVUE)
    
    for _ in range(n_simulations):
        # Generate sample from Exp(λ)
        sample = np.random.exponential(scale=1/true_lambda, size=n)
        
        sum_x = np.sum(sample)
        mean_x = np.mean(sample)
        
        # Calculate different estimators
        est_a = n / sum_x  # Option a
        est_b = 1 / mean_x  # Option b (same as a)
        est_c = mean_x / n  # Option c
        est_d = n * mean_x  # Option d
        est_corrected = (n - 1) / sum_x  # True UMVUE
        
        estimates_a.append(est_a)
        estimates_b.append(est_b)
        estimates_c.append(est_c)
        estimates_d.append(est_d)
        estimates_corrected.append(est_corrected)
    
    # Calculate statistics
    mean_a = np.mean(estimates_a)
    mean_b = np.mean(estimates_b)
    mean_c = np.mean(estimates_c)
    mean_d = np.mean(estimates_d)
    mean_corrected = np.mean(estimates_corrected)
    
    bias_a = mean_a - true_lambda
    bias_b = mean_b - true_lambda
    bias_c = mean_c - true_lambda
    bias_d = mean_d - true_lambda
    bias_corrected = mean_corrected - true_lambda
    
    var_a = np.var(estimates_a, ddof=1)
    var_b = np.var(estimates_b, ddof=1)
    var_c = np.var(estimates_c, ddof=1)
    var_d = np.var(estimates_d, ddof=1)
    var_corrected = np.var(estimates_corrected, ddof=1)
    
    mse_a = bias_a**2 + var_a
    mse_b = bias_b**2 + var_b
    mse_c = bias_c**2 + var_c
    mse_d = bias_d**2 + var_d
    mse_corrected = bias_corrected**2 + var_corrected
    
    # Store results
    results['n'].append(n)
    results['option_a'].append((mean_a, bias_a, var_a, mse_a))
    results['option_b'].append((mean_b, bias_b, var_b, mse_b))
    results['option_c'].append((mean_c, bias_c, var_c, mse_c))
    results['option_d'].append((mean_d, bias_d, var_d, mse_d))
    results['corrected'].append((mean_corrected, bias_corrected, var_corrected, mse_corrected))
    
    # Print results
    print(f"\nOption a: n / Σ Xᵢ")
    print(f"  Mean estimate: {mean_a:.6f}")
    print(f"  Bias: {bias_a:.6f}")
    print(f"  Variance: {var_a:.6f}")
    print(f"  MSE: {mse_a:.6f}")
    
    print(f"\nOption b: 1 / X̄ (same as option a)")
    print(f"  Mean estimate: {mean_b:.6f}")
    print(f"  Bias: {bias_b:.6f}")
    print(f"  Variance: {var_b:.6f}")
    print(f"  MSE: {mse_b:.6f}")
    
    print(f"\nOption c: X̄ / n")
    print(f"  Mean estimate: {mean_c:.6f}")
    print(f"  Bias: {bias_c:.6f}")
    print(f"  Variance: {var_c:.6f}")
    print(f"  MSE: {mse_c:.6f}")
    
    print(f"\nOption d: n · X̄")
    print(f"  Mean estimate: {mean_d:.6f}")
    print(f"  Bias: {bias_d:.6f}")
    print(f"  Variance: {var_d:.6f}")
    print(f"  MSE: {mse_d:.6f}")
    
    print(f"\nCorrected (n-1) / Σ Xᵢ (True UMVUE):")
    print(f"  Mean estimate: {mean_corrected:.6f}")
    print(f"  Bias: {bias_corrected:.6f}")
    print(f"  Variance: {var_corrected:.6f}")
    print(f"  MSE: {mse_corrected:.6f}")

# Create visualization
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle(f'Comparison of Estimators for λ (True λ = {true_lambda})', fontsize=16, fontweight='bold')

# Extract data for plotting
n_values = results['n']
bias_a = [x[1] for x in results['option_a']]
bias_c = [x[1] for x in results['option_c']]
bias_d = [x[1] for x in results['option_d']]
bias_corrected = [x[1] for x in results['corrected']]

var_a = [x[2] for x in results['option_a']]
var_c = [x[2] for x in results['option_c']]
var_d = [x[2] for x in results['option_d']]
var_corrected = [x[2] for x in results['corrected']]

mse_a = [x[3] for x in results['option_a']]
mse_c = [x[3] for x in results['option_c']]
mse_d = [x[3] for x in results['option_d']]
mse_corrected = [x[3] for x in results['corrected']]

mean_a = [x[0] for x in results['option_a']]
mean_c = [x[0] for x in results['option_c']]
mean_d = [x[0] for x in results['option_d']]
mean_corrected = [x[0] for x in results['corrected']]

# Plot 1: Bias
axes[0, 0].plot(n_values, bias_a, 'o-', label='Option a: n/ΣXᵢ', linewidth=2, markersize=8)
axes[0, 0].plot(n_values, bias_c, 's-', label='Option c: X̄/n', linewidth=2, markersize=8)
axes[0, 0].plot(n_values, bias_d, '^-', label='Option d: n·X̄', linewidth=2, markersize=8)
axes[0, 0].plot(n_values, bias_corrected, 'd-', label='Corrected: (n-1)/ΣXᵢ', linewidth=2, markersize=8)
axes[0, 0].axhline(y=0, color='r', linestyle='--', alpha=0.5, label='Unbiased')
axes[0, 0].set_xlabel('Sample Size (n)', fontsize=12)
axes[0, 0].set_ylabel('Bias', fontsize=12)
axes[0, 0].set_title('Bias Comparison', fontsize=14, fontweight='bold')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Variance
axes[0, 1].plot(n_values, var_a, 'o-', label='Option a: n/ΣXᵢ', linewidth=2, markersize=8)
axes[0, 1].plot(n_values, var_c, 's-', label='Option c: X̄/n', linewidth=2, markersize=8)
axes[0, 1].plot(n_values, var_d, '^-', label='Option d: n·X̄', linewidth=2, markersize=8)
axes[0, 1].plot(n_values, var_corrected, 'd-', label='Corrected: (n-1)/ΣXᵢ', linewidth=2, markersize=8)
axes[0, 1].set_xlabel('Sample Size (n)', fontsize=12)
axes[0, 1].set_ylabel('Variance', fontsize=12)
axes[0, 1].set_title('Variance Comparison', fontsize=14, fontweight='bold')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].set_yscale('log')

# Plot 3: MSE
axes[1, 0].plot(n_values, mse_a, 'o-', label='Option a: n/ΣXᵢ', linewidth=2, markersize=8)
axes[1, 0].plot(n_values, mse_c, 's-', label='Option c: X̄/n', linewidth=2, markersize=8)
axes[1, 0].plot(n_values, mse_d, '^-', label='Option d: n·X̄', linewidth=2, markersize=8)
axes[1, 0].plot(n_values, mse_corrected, 'd-', label='Corrected: (n-1)/ΣXᵢ', linewidth=2, markersize=8)
axes[1, 0].set_xlabel('Sample Size (n)', fontsize=12)
axes[1, 0].set_ylabel('MSE', fontsize=12)
axes[1, 0].set_title('Mean Squared Error Comparison', fontsize=14, fontweight='bold')
axes[1, 0].legend()
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].set_yscale('log')

# Plot 4: Mean Estimate
axes[1, 1].plot(n_values, mean_a, 'o-', label='Option a: n/ΣXᵢ', linewidth=2, markersize=8)
axes[1, 1].plot(n_values, mean_c, 's-', label='Option c: X̄/n', linewidth=2, markersize=8)
axes[1, 1].plot(n_values, mean_d, '^-', label='Option d: n·X̄', linewidth=2, markersize=8)
axes[1, 1].plot(n_values, mean_corrected, 'd-', label='Corrected: (n-1)/ΣXᵢ', linewidth=2, markersize=8)
axes[1, 1].axhline(y=true_lambda, color='r', linestyle='--', linewidth=2, alpha=0.7, label=f'True λ = {true_lambda}')
axes[1, 1].set_xlabel('Sample Size (n)', fontsize=12)
axes[1, 1].set_ylabel('Mean Estimate', fontsize=12)
axes[1, 1].set_title('Mean Estimate Comparison', fontsize=14, fontweight='bold')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/vercel/sandbox/exponential_umvue_verification.png', dpi=300, bbox_inches='tight')
print(f"\n{'='*80}")
print("Plot saved as 'exponential_umvue_verification.png'")
print(f"{'='*80}")

# Summary
print(f"\n{'='*80}")
print("SUMMARY")
print(f"{'='*80}")
print("\nBased on the simulation results:")
print("\n1. Option a (n/ΣXᵢ) and Option b (1/X̄) are IDENTICAL")
print("   - They have small positive bias that decreases as n increases")
print("   - Among the given options, they are the BEST estimators")
print("\n2. Option c (X̄/n) is heavily biased (underestimates λ)")
print("\n3. Option d (n·X̄) is heavily biased (overestimates λ)")
print("\n4. The true UMVUE is (n-1)/ΣXᵢ, which is unbiased")
print("   - For large n, n/(n-1) ≈ 1, so option a ≈ true UMVUE")
print("\n✓ ANSWER: Option a (or b) is the correct answer among the given choices")
print(f"{'='*80}\n")
