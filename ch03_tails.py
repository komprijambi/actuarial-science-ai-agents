"""Chapter 3: light- and heavy-tailed claim-size distributions with the same mean."""
import numpy as np
from scipy import stats

mean = 10_000
dists = {
    "Exponential": stats.expon(scale=mean),
    "Gamma(k=2)": stats.gamma(a=2, scale=mean / 2),
    "Lognormal(s=1.2)": stats.lognorm(s=1.2, scale=mean * np.exp(-1.2**2 / 2)),
    "Pareto(a=3)": stats.lomax(c=3, scale=mean * 2),   # Pareto Type II, mean = scale / (a - 1)
}
print(f"{'distribution':18} {'mean':>8} {'P(X>50k)':>10} {'P(X>100k)':>11} {'99.5% quantile':>15}")
for name, d in dists.items():
    print(f"{name:18} {d.mean():8.0f} {d.sf(50_000):10.5f} {d.sf(100_000):11.6f} {d.ppf(0.995):15,.0f}")

# Claim counts
print("P(N=0..4), Poisson(2):", np.round(stats.poisson(2).pmf(range(5)), 4))
print("P(N>=3), Binomial(100, 0.02):", round(stats.binom(100, 0.02).sf(2), 4))
