import json, os, re

with open("tools/pass_n_plus_1_deep_scanner.py", "r") as f:
    code = f.read()

# Let's inspect the idiom matches and AN_anh matches
from pass_n_plus_1_deep_scanner import idiom_matches, leak_matches, pronoun_matches

print("=== IDIOM MATCHES DETAILS ===")
for name, list_items in idiom_matches.items():
    print(f"\n--- {name} ({len(list_items)}) ---")
    for fp, lbl, text in list_items:
        print(f"[{fp}:{lbl}]: {text}")

print("\n=== AN_ANH MATCHES DETAILS ===")
for fp, lbl, matched, text in pronoun_matches["AN_anh (Sisterly says anh)"]:
    print(f"[{fp}:{lbl}] ({matched}): {text}")

print(f"\n=== LEAK MATCHES DETAILS ({len(leak_matches)}) ===")
for fp, lbl, leaks, text in leak_matches:
    print(f"[{fp}:{lbl}] {leaks}: {text}")
