#!/usr/bin/env python3
"""generate_synthetic_data_v2.py – Improved synthetic leads with strong signal.

Changes:
- Only 10 noise features.
- Stronger, correlated shipment values tied to company size.
- Stronger latent intent signal from country‑product pairs.
"""

import numpy as np
import pandas as pd
from pathlib import Path

SEED = 42
np.random.seed(SEED)
N = 50000

# --- 1. Company base ---
employees = np.random.lognormal(mean=3.0, sigma=1.5, size=N)
revenue = employees * np.random.uniform(0.1, 0.3, size=N)

# --- 2. HS codes ---
hs_furniture = [9401, 9402, 9403, 9405]
hs_equipment = [8429, 8431, 8479]
all_hs = hs_furniture + hs_equipment

# Dictionary to store HS shipment columns
hs_cols = {}
for code in all_hs:
    base = np.random.exponential(scale=50000, size=N)
    val = base * (employees / 100) * np.random.uniform(0.5, 1.5, size=N)
    hs_cols[f'hs_{code}'] = val

# --- 3. Other informative features ---
web_sentiment = np.random.normal(0.0, 0.5, N).clip(-1, 1)
trade_show_count = np.random.poisson(lam=(employees/200).clip(0.5, 3), size=N).clip(0, 10)
linkedin_followers = np.random.lognormal(6.0, 1.2, size=N).astype(int)
credit_rating = np.random.normal(650, 100, N).clip(300, 850)
country_region = np.random.randint(0, 10, size=N)

# --- 4. Strong latent intent signal ---
latent = np.zeros(N)

mask_f = np.isin(country_region, [0, 3])
for c in hs_furniture:
    latent[mask_f] += hs_cols[f'hs_{c}'][mask_f] * 3e-7

mask_e = np.isin(country_region, [5, 8])
for c in hs_equipment:
    latent[mask_e] += hs_cols[f'hs_{c}'][mask_e] * 3.5e-7

latent += web_sentiment * 0.5
latent += np.log1p(employees) * 0.2

prob = 1 / (1 + np.exp(-latent))
high_intent = (np.random.rand(N) < prob).astype(int)

# --- 5. Minimal noise (10 columns) ---
noise = {f'noise_{i}': np.random.normal(0, 1, N) for i in range(1, 11)}

# --- 6. Build DataFrame ---
data = {
    'employees': employees,
    'annual_revenue_mm': revenue,
    'web_sentiment': web_sentiment,
    'trade_show_count': trade_show_count,
    'linkedin_followers': linkedin_followers,
    'credit_rating': credit_rating,
    'country_region': country_region,
}
# Merge HS columns and noise
data.update(hs_cols)
data.update(noise)
data['high_intent'] = high_intent

df = pd.DataFrame(data)
df.insert(0, 'lead_id', range(1, N+1))

# --- 7. Save ---
out_path = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ/leads_v2.csv")
df.to_csv(out_path, index=False)
print(f"Saved {out_path}")
print(f"Shape: {df.shape}")
print(f"High‑intent ratio: {df['high_intent'].mean():.3f}")
