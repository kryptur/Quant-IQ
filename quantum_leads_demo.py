#!/usr/bin/env python3
"""QuantIQ Client Demo – Fetch quantum‑scored leads from the API.

Usage:
    python quantum_leads_demo.py
    python quantum_leads_demo.py 20   # get 20 leads (Pro only)
"""

import sys
import json
from urllib.request import urlopen, Request
from urllib.error import URLError

API_BASE = "http://46.224.200.113:8001"

def main():
    # How many leads?
    limit = 5
    if len(sys.argv) > 1:
        try:
            limit = int(sys.argv[1])
        except ValueError:
            print("Invalid number, using default 5.")

    # 1. Check API status
    try:
        resp = urlopen(f"{API_BASE}/")
        status = json.loads(resp.read())
        print(f"QuantIQ API Status: {status['service']}")
        print(f"Leads available: {status['leads_loaded']:,}\n")
    except URLError:
        print("Error: Could not reach the QuantIQ API. Is the server running?")
        return

    # 2. Get leads
    url = f"{API_BASE}/leads?limit={limit}"
    try:
        resp = urlopen(url)
        leads = json.loads(resp.read())
    except Exception as e:
        print(f"Error fetching leads: {e}")
        return

    if not leads:
        print("No leads returned.")
        return

    # 3. Display table
    print(f"{'Lead ID':<10} {'Intent':<8} {'Quantum Score':<15} {'Classical Score':<15}")
    print("-" * 48)
    for lead in leads:
        intent = "HOT 🔥" if lead['intent'] == 'High' else "COLD ❄️"
        print(f"{lead['lead_id']:<10} {intent:<8} {lead['quantum_score']:<15} {lead['classical_score']:<15}")

    # 4. Upgrade hint
    if limit <= 5:
        print("\n💡 FREE TIER: You are seeing up to 5 leads.")
        print("   Upgrade to PRO for 500 leads/day, CRM sync, and more.")
        print(f"   Visit {API_BASE}/dashboard and click 'Upgrade to Pro'.")
    else:
        print(f"\n💎 PRO TIER: Showing {len(leads)} leads.")

if __name__ == "__main__":
    main()
