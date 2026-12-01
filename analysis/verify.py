"""Recompute aggregate metrics, not experimental authenticity."""
from pathlib import Path
import csv
import hashlib

ROOT = Path(__file__).resolve().parents[1]

def read(name):
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def reduction(base, qk):
    return 100 * (1 - qk / base)

manifest = ROOT / "SHA256SUMS"
if manifest.exists():
    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, path = line.split("  ", 1)
        require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected, f"Hash mismatch: {path}")
    print("Package checksums: OK")

base, qk = read("tier2-v1.3.0.csv")
for row in (base, qk):
    require(int(row["total_tokens"]) == sum(int(row[k]) for k in ("cached_input", "uncached_input", "output")), "Token total mismatch")
    require(0 <= int(row["approved"]) <= int(row["attempts"]), "Invalid approval count")
for k in ("total_tokens", "cached_input", "uncached_input", "output"):
    print(f"Tier 2 {k} reduction: {reduction(int(base[k]), int(qk[k])):.2f}%")
for row in (base, qk):
    print(f"{row['arm']} approval: {int(row['approved']) / int(row['attempts']):.2%}")

def weighted(row):
    return int(row["uncached_input"]) + .1 * int(row["cached_input"]) + 8 * int(row["output"])

print(f"Illustrative weighted cost reduction: {reduction(weighted(base), weighted(qk)):.2f}%")
projects = read("tier2-projects.csv")
for row, field in ((base, "baseline_approved"), (qk, "qk_approved")):
    require(sum(int(p[field]) for p in projects) == int(row["approved"]), "Project approval mismatch")
    require(sum(int(p["attempts_per_arm"]) for p in projects) == int(row["attempts"]), "Project attempts mismatch")
for row in read("historical-c4.38.1-patch.csv"):
    require(int(row["input"]) == int(row["cached_input"]) + int(row["uncached_input"]), "Historical input mismatch")
    require(int(row["total_tokens"]) == int(row["input"]) + int(row["output"]), "Historical total mismatch")
    if row["host_applied"]:
        require(int(row["host_applied"]) == int(row["valid_deliveries"]) + int(row["applied_external_fail"]), "Historical host outcome mismatch")
print("Aggregate arithmetic checks: OK. No independent experiment was executed.")
