#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two sentence BTC call for tomorrow (9 December 2026) to
/output/entry.txt. Pure stdlib, no network calls.
"""
import os

ENTRY = (
    "Bitcoin breaks above $48,700 and runs toward $50,000 tomorrow as spot ETF "
    "inflows return and shorts are forced to cover once the 24-hour high gives "
    "way. Invalidation: a 4-hour close below $45,700."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(f"entry.txt: {len(ENTRY)} characters")
