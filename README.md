# Actuarial Science in the Age of AI Agents: companion code (free chapters)

Free, runnable Python code that goes with Part I of
**[Actuarial Science in the Age of AI Agents: Probability, Pricing, Reserving and Risk with Python](https://leanpub.com/actuarialscienceaiagents)** by Kompri (Avicenna Library, 2026).

The book explains the core of actuarial science step by step, from probability and
interest to life contingencies, reserving and risk, with tested Python code for every
method, and shows how actuaries can use AI agents safely.

## What is in this repository

| File | Chapter | What it does |
|---|---|---|
| `ch02_bayes_moments.py` | 2. Probability Essentials | Law of total probability and Bayes' theorem for driver risk classes; mean, variance and SD of a claim |
| `ch03_tails.py` | 3. Distributions for Risk | Four claim-size distributions with the same mean but very different tails; Poisson and binomial claim counts |
| `ch04_present_value_monte_carlo.py` | 4. Python for Actuaries | Present value of cash flows; Monte Carlo simulation of aggregate claims checked against the theoretical mean |

## Run it

```bash
pip install -r requirements.txt
python ch02_bayes_moments.py
python ch03_tails.py
python ch04_present_value_monte_carlo.py
```

## The complete book

The full book continues with financial mathematics (annuities, loans, bonds, duration
and immunisation), survival models and life tables, life insurance and annuity
mathematics, premiums and reserves, general insurance and loss reserving, risk and
capital, and five chapters on AI agents for actuaries, plus formulas, tables, an exam
guide and all the Python code.

- Leanpub: https://leanpub.com/actuarialscienceaiagents
- All books: https://avicennalibrary.com

## About the author

Kompri is an Indonesian academic, author and educator based in Jambi, Indonesia,
with more than seventeen years of academic experience and some fifty published books.

## License

The code in this repository is released under the MIT License. The book text is
not included and remains under the author's copyright. The code is for learning and
is not professional actuarial advice.
