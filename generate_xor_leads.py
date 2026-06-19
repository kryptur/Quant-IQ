#!/usr/bin/env python3
"""generate_xor_leads.py – Synthetic leads with XOR latent pattern.

Two key features (x1, x2) form an XOR pattern for high‑intent.
Other trade features are added but not strong enough to break XOR.
"""

import numpy as np
import pandas as pd
from pathlib import Path

SEED = 42
np.random.seed(SEED)
N = 50000

# --- XOR signal: two latent variables ---
x1 = np.random.uniform(-1, 1, N)
x2 = np.random.uniform(-1, 1, N)
# XOR: high‑intent if x1*x2 > 0 (both same sign, i.e., top‑right and bottom‑left)
xor_intent = ((x1 * x2) > 0).astype(int)

# --- Additional trade features (informative but not decisive) ---
employees = np.random.lognormal(3, 1.5, N)
revenue = employees * np.random.uniform(0.1, 0.3, N)
web_sentiment = np.random.normal(0, 0.3, N).clip(-1, 1)
trade_show_count = np.random.poisson(1.5, N)
linkedin_followers = np.random.lognormal(6, 1.2, N).astype(int)
credit_rating = np.random.normal(650, 100, N).clip(300, 850)
country_region = np.random.randint(0, 10, N)

# HS codes (correlated with XOR but with noise)
for code in [9401, 9402, 9403, 9405, 8429, 8431, 8479]:
    # base correlated with XOR slightly
    base = np.random.exponential(50000, N) + xor_intent * 20000
    val = base * (employees / 100)
    locals()[f'hs_{code}'] = val

# --- Build DataFrame ---
data = {
    'x1': x1, 'x2': x2,
    'employees': employees,
    'annual_revenue_mm': revenue,
    'web_sentiment': web_sentiment,
    'trade_show_count': trade_show_count,
    'linkedin_followers': linkedin_followers,
    'credit_rating': credit_rating,
    'country_region': country_region,
}
for code in [9401, 9402, 9403, 9405, 8429, 8431, 8479]:
    data[f'hs_{code}'] = locals()[f'hs_{code}']

# Add 5 light noise features
for i in range(1, 6):
    data[f'noise_{i}'] = np.random.normal(0, 0.5, N)

data['high_intent'] = xor_intent

df = pd.DataFrame(data)
df.insert(0, 'lead_id', range(1, N+1))

out = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ/leads_xor.csv")
df.to_csv(out, index=False)
print(f"Saved {out}, shape {df.shape}, high‑intent ratio {df['high_intent'].mean():.3f}")
