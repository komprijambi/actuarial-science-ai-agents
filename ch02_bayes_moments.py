"""Chapter 2: Bayes' theorem and moments for a simple insurance portfolio."""

# Risk classes of drivers: prior share and annual claim probability
classes = {"low": (0.60, 0.05), "medium": (0.30, 0.15), "high": (0.10, 0.40)}

p_claim = sum(w * p for w, p in classes.values())          # law of total probability
print(f"P(claim) = {p_claim:.4f}")
for name, (w, p) in classes.items():
    print(f"P({name:6} | claim) = {w * p / p_claim:.4f}")  # Bayes' theorem

# Claim amount X: 0 w.p. 0.90, 1,000 w.p. 0.08 and 10,000 w.p. 0.02
values, probs = [0, 1_000, 10_000], [0.90, 0.08, 0.02]
EX = sum(v * q for v, q in zip(values, probs))
EX2 = sum(v * v * q for v, q in zip(values, probs))
var = EX2 - EX**2
print(f"E[X] = {EX:,.0f}   Var[X] = {var:,.0f}   SD = {var ** 0.5:,.1f}")
