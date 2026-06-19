import requests, sys

KEY = "qt-550e8400-e29b-41d4-rama-446655440000"
limit = int(sys.argv[1]) if len(sys.argv) > 1 else 11

resp = requests.get(f"http://46.224.200.113:8001/api/v1/leads?api_key={KEY}&limit={limit}")
data = resp.json()

print(f"API key: {KEY}  |  call #{data['usage']['call_number']}\n")
for ld in data["leads"]:
    print(f"{ld['lead_id']:<6} intent={ld['intent']}  QK={ld['score_quantum_kernel']:.3f}  RBF={ld['score_classical_rbf']:.3f}")

print("\nAnalytical graphs:")
for name, path in data["graphs"].items():
    print(f"  {name}: http://46.224.200.113:8001{path}")
