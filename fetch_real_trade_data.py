#!/usr/bin/env python3
"""fetch_real_trade_data.py – Pull real furniture/equipment trade from UN Comtrade (free API)."""

import requests, time, pandas as pd
from pathlib import Path

BASE = Path("/home/rrmr/Desktop/RRMR/BProjects/BorelSIgmaInc/Projects/Research Projects/Kryptur/QuantIQ")
# Furniture (HS 94) and Equipment (HS 84) – example codes
codes = ['9401','9402','9403','9405','8429','8431','8479']
# Major countries – reporters (USA, Vietnam, Germany, etc.)
reporters = [842, 704, 276, 392, 410]  # USA, VNM, DEU, GBR, JPN
year = '2023'

all_rows = []
for r in reporters:
    for c in codes[:2]:   # first two codes only – demo
        url = f"https://comtradeapi.un.org/api/v1/get/C/A/HS?reporterCode={r}&period={year}&cmdCode={c}&partnerCode=0&flowCode=-1"
        try:
            resp = requests.get(url, timeout=30)
            data = resp.json()
            if 'data' in data:
                for item in data['data']:
                    all_rows.append({
                        'reporter': item.get('reporterISO'),
                        'partner': item.get('partnerISO'),
                        'cmdCode': item.get('cmdCode'),
                        'primaryValue': item.get('primaryValue', 0)
                    })
            print(f"Reporter {r} code {c}: {len(data.get('data',[]))} records")
            time.sleep(1.5)
        except Exception as e:
            print(f"Error {r}/{c}: {e}")

df = pd.DataFrame(all_rows)
df.to_csv(BASE / "uncomtrade_real_trade.csv", index=False)
print(f"Saved {len(df)} real trade records to uncomtrade_real_trade.csv")
print(df.head())
