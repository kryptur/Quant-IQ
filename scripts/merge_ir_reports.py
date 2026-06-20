#!/usr/bin/env python3
"""Merge IR_1.md and IR_2.md into a single cleaned markdown source."""

import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "IR_merged.md"

REPLACEMENTS = [
    (r"\u2014", "-"),
    (r"\u2013", "-"),
    (r"\u2011", "-"),
    (r"\u2010", "-"),
    (r"Confidential — Prepared", "Confidential - Prepared"),
    (r"Vast\.ai", "a commercial GPU cloud marketplace"),
    (r"rented via Vast\.ai", "rented via a commercial GPU cloud provider"),
    (r"on the Vast\.ai marketplace", "on a commercial GPU spot marketplace"),
    (r"Vast\.ai spot pricing", "GPU cloud spot pricing"),
    (r"Hetzner virtual private server", "Cloud virtual private server"),
    (r"Hetzner VPS", "cloud-hosted server"),
    (r"The Hetzner VPS", "The cloud-hosted server"),
    (r"Hetzner CPX62", "cloud compute instance"),
    (r"IBM's superconducting-qubit \"Eagle\" processor, accessed under the name `ibm_sherbrooke` via IBM's pay-as-you-go Quantum service",
     "a commercial 127-qubit superconducting quantum processor accessed via a pay-as-you-go quantum cloud service"),
    (r"IBM Eagle processor", "commercial superconducting QPU"),
    (r"real IBM Eagle hardware", "real quantum hardware"),
    (r"IBM's published rate", "the provider's published rate"),
    (r"IBM quantum-processing-unit time", "commercial QPU time"),
    (r"IBM \texttt{ibm\\_marrakesh}", "a commercial 156-qubit superconducting processor"),
    (r"ibm\\_marrakesh", "commercial QPU backend"),
    (r"ibm\\_sherbrooke", "commercial QPU backend"),
    (r"IBM \texttt{ibm\\_sherbrooke}", "commercial superconducting QPU"),
    (r"127-qubit IBM Eagle superconducting processor \(e\.g\., ibm\\_sherbrooke\)",
     "127-qubit commercial superconducting processor"),
    (r"127-qubit IBM Eagle", "127-qubit commercial superconducting"),
    (r"Median Observed Value \(ibm\\_sherbrooke\)", "Median Observed Value (commercial QPU)"),
    (r"at IBM's published rate", "at published QPU rates"),
    (r"IBM QPU", "commercial QPU"),
    (r"real IBM hardware", "real quantum hardware"),
    (r"Raja Ram\b", "Raja Ram M"),
]


def clean_text(text: str) -> str:
    for old, new in REPLACEMENTS:
        text = re.sub(old, new, text)
    text = re.sub(r"!\[\]\[image\d+\]", "", text)
    text = re.sub(r"!\[.*?\]\[image\d+\]", "", text)
    text = re.sub(r"^!\[\]\[image\d+\]\s*$", "", text, flags=re.MULTILINE)
    lines = []
    for line in text.splitlines():
        if re.match(r"^\[image\d+\]:", line):
            continue
        if line.strip().startswith("<data:image"):
            continue
        lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def load_part(path: Path) -> str:
    return clean_text(path.read_text(encoding="utf-8"))


def main() -> None:
    ir1 = load_part(BASE / "IR_1.md")
    ir2 = load_part(BASE / "IR_2.md")

    merged = f"""---
title: Investor Relations
---

# Investor Relations

## QuantIQ: Quantum-Enhanced Trade Intelligence and Lead Generation

*Merged technical treatise and investor discussion document.*

---

# Part I: Computational Transport Dynamics and Quantum-Enhanced Spectral Methods

{ir1}

---

# Part II: Quantum-Enhanced B2B Lead Generation

{ir2}
"""
    OUT.write_text(merged, encoding="utf-8")
    print(f"Wrote {OUT} ({len(merged):,} chars)")


if __name__ == "__main__":
    main()
