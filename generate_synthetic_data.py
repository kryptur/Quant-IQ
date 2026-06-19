#!/usr/bin/env python3
"""generate_synthetic_data.py – Create a 50k‑sample synthetic lead dataset for QuantIQ.

Generates 210 features including:
  - Trade volumes by HS code (furniture & equipment)
  - Web sentiment scores
  - Company size (employees, revenue)
  - Trade show frequency, credit rating, LinkedIn followers
  - Latent patterns: high‑intent leads cluster by country‑product pairs
Output: leads.csv (50,000 rows × 213 columns including ID, label, and 210 features)
"""

import numpy as np
import pandas as pd
from pathlib import Path

SEED = 42
np.random.seed(SEED)

N = 50000  # total leads
N_FEAT = 210  # enriched features

# --- 1. Generate simple features with realistic distributions ---
data = {}

# Company size
data['employees'] = np.random.lognormal(mean=3.0, sigma=1.5, size=N)  # range ~20-5000
data['annual_revenue_mm'] = data['employees'] * np.random.uniform(0.05, 0.3, size=N)

# Trade volume signals (multiple HS codes)
# Furniture HS codes: 9401-9403, 9405; Equipment: 8429, 8431, 8479 etc.
# We'll create 50 features "hs_{code}_shipment_value"
hs_codes_furniture = [9401, 9402, 9403, 9405]
hs_codes_equipment = [8429, 8431, 8479, 8481, 8483]
hs_codes = hs_codes_furniture + hs_codes_equipment
for code in hs_codes:
    # base shipment value, scaled by company size
    base = np.random.exponential(scale=50000, size=N)
    data[f'hs_{code}_shipment_value'] = base * (data['employees'] / 100)

# Additional HS codes (filler to reach 50) with less signal
for i in range(10, 46):  # 36 extra codes
    code = 8400 + i
    data[f'hs_{code}_shipment_value'] = np.random.exponential(scale=20000, size=N)

# Web sentiment (range -1 to 1)
data['web_sentiment'] = np.random.normal(0.2, 0.3, N).clip(-1, 1)

# Trade show presence (count per year)
data['trade_show_count'] = np.random.poisson(lam=1.5, size=N).clip(0, 10)

# LinkedIn followers
data['linkedin_followers'] = (np.random.lognormal(6.0, 1.2, size=N)).astype(int)

# Credit rating (score 300-850)
data['credit_rating'] = np.random.normal(650, 100, N).clip(300, 850)

# Country of origin (as region code 0-9)
data['country_region'] = np.random.randint(0, 10, N)

# --- 2. Create latent high‑intent signal based on country‑product pairs ---
# High‑intent leads are more likely if certain country‑product pairs match.
# We'll compute a latent score and then assign label with threshold.
latent_score = np.zeros(N)

# Example: furniture‑heavy countries (0,3) with high shipment of furniture HS codes
furniture_hs = [f'hs_{c}_shipment_value' for c in hs_codes_furniture]
equipment_hs = [f'hs_{c}_shipment_value' for c in hs_codes_equipment]

# For country regions 0,3, large furniture shipments increase intent
mask_furniture_country = np.isin(data['country_region'], [0, 3])
if mask_furniture_country.sum() > 0:
    latent_score[mask_furniture_country] += (
        np.sum([data[f][mask_furniture_country] for f in furniture_hs], axis=0) * 1e-7
    )

# For regions 5,8, equipment shipments increase intent
mask_equip_country = np.isin(data['country_region'], [5, 8])
if mask_equip_country.sum() > 0:
    latent_score[mask_equip_country] += (
        np.sum([data[f][mask_equip_country] for f in equipment_hs], axis=0) * 1.2e-7
    )

# Web sentiment positive bias
latent_score += data['web_sentiment'] * 0.3

# Larger companies slightly higher intent
latent_score += np.log1p(data['employees']) * 0.1

# Normalize to probability
prob = 1 / (1 + np.exp(-latent_score))  # sigmoid

# Assign labels: 1 = high‑intent, 0 = low‑intent
data['high_intent'] = (np.random.rand(N) < prob).astype(int)

# --- 3. Add noise features (to reach 210 total) ---
# we already have: employees, revenue (2) + 50 HS features + sentiment + trade_show + linkedin + credit + region = 56
# Need 154 more. Create random noise features.
for i in range(1, 155):
    data[f'noise_{i}'] = np.random.normal(0, 1, N)

# --- 4. Combine into DataFrame ---
df = pd.DataFrame(data)

# Add unique lead ID
df.insert(0, 'lead_id', range(1, N+1))

# --- 5. Save ---
output_dir = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "leads.csv"
df.to_csv(output_path, index=False)

print(f"Synthetic dataset saved: {output_path}")
print(f"Shape: {df.shape}")
print(f"High‑intent ratio: {df['high_intent'].mean():.3f}")
print("Columns:", list(df.columns[:10]), "...")
