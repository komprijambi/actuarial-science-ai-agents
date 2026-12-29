"""Chapter 4: present value of cash flows, and Monte Carlo simulation of a
portfolio's aggregate annual claims (Poisson counts, lognormal sizes)."""
import numpy as np

# Present value of five payments of 1,000 at 5% interest
cf = np.array([1000, 1000, 1000, 1000, 1000])
t = np.arange(1, 6)
print(f"present value     {(cf * 1.05 ** -t).sum():11,.2f}\n")

# Aggregate claims
rng = np.random.default_rng(2026)
n_sims, lam = 100_000, 50                 # 50 expected claims per year
mu, sigma = np.log(8_000), 0.9            # lognormal severity

counts = rng.poisson(lam, n_sims)
totals = np.array([rng.lognormal(mu, sigma, k).sum() for k in counts])
theory_mean = lam * np.exp(mu + sigma**2 / 2)

print(f"simulated mean    {totals.mean():11,.0f}")
print(f"theoretical mean  {theory_mean:11,.0f}")
print(f"standard error    {totals.std(ddof=1) / np.sqrt(n_sims):11,.0f}")
for q in (0.95, 0.99, 0.995):
    print(f"{q:.1%} quantile    {np.quantile(totals, q):11,.0f}")
