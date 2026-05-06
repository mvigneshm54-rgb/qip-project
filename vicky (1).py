import json
from math import gcd
from functools import reduce

# -------------------------------------------------------
# Plant Nanoparticle Analyzer — VS Code version
# Run: python vicky.py
# Make sure data.json is in the same folder!
# -------------------------------------------------------

# Load dataset
with open("data.json") as f:
    data = json.load(f)

# Convert size range (e.g. "20-50") to average
def avg_size(size):
    low, high = map(int, size.split("-"))
    return (low + high) / 2

# Scoring logic
def score(p):
    s = 0
    s += (100 - avg_size(p["size_nm"]))   # Smaller size = better
    s += abs(p["zeta_mV"])                 # More negative zeta = better
    if p["antimicrobial"].lower() == "strong":
        s += 30
    else:
        s += 10
    return s

# Simplify a list of numbers using GCD
def simplify_ratio(values):
    int_vals = [round(v) for v in values]
    common = reduce(gcd, int_vals)
    return [v // common for v in int_vals]

# Main analysis function
def analyze(plants_input):
    selected = []

    # Match entered names to dataset
    for name in plants_input:
        name = name.strip().lower()
        matched = False
        for plant in data:
            if name in plant["plant"].lower():
                selected.append(plant)
                matched = True
                break
        if not matched:
            print(f"  ⚠️  '{name}' not found in database — skipping")

    if len(selected) < 2:
        print("\n❌ Need at least 2 valid plants to compare. Please try again.\n")
        return

    print("\n" + "=" * 55)
    print("  ANALYSIS RESULTS")
    print("=" * 55)

    # Calculate scores
    scores = [score(p) for p in selected]
    total  = sum(scores)
    ratios = simplify_ratio(scores)

    # Find best plant
    best = selected[scores.index(max(scores))]

    print(f"\n🌟 Best Plant for Treatment:")
    print(f"   {best['plant']}")
    print(f"   Score       : {score(best):.1f}")
    print(f"   Size        : {best['size_nm']} nm")
    print(f"   Zeta        : {best['zeta_mV']} mV")
    print(f"   Antimicrobial: {best['antimicrobial']}")

    print(f"\n📊 Score Breakdown & Treatment Ratio:")
    print(f"   {'Plant':<40} {'Score':>6}  {'%':>5}  Ratio")
    print(f"   {'-'*60}")
    for i, p in enumerate(selected):
        pct = (scores[i] / total) * 100
        print(f"   {p['plant']:<40} {scores[i]:>6.1f}  {pct:>4.1f}%  {ratios[i]}")

    ratio_str = " : ".join(str(r) for r in ratios)
    names_str = " : ".join(p["plant"].split("(")[0].strip() for p in selected)
    print(f"\n✅ Recommended Treatment Ratio:")
    print(f"   {names_str}")
    print(f"   = {ratio_str}")
    print("=" * 55 + "\n")

# -----------------------------------------------------------
# Entry point
# -----------------------------------------------------------
print("\n🌿 Plant Nanoparticle Treatment Analyzer")
print("   Enter 2 to 3 plant names, separated by commas.")
print("   Example: Neem, Tulsi, Aloe vera\n")

while True:
    raw = input("Enter plants: ").strip()
    if not raw:
        print("   Please enter at least 2 plant names.\n")
        continue

    plant_list = [p.strip() for p in raw.split(",") if p.strip()]

    if len(plant_list) < 2:
        print("   ⚠️  Please enter at least 2 plants separated by commas.\n")
        continue
    if len(plant_list) > 3:
        print("   ⚠️  Please enter a maximum of 3 plants.\n")
        continue

    analyze(plant_list)

    again = input("🔄 Analyze another set? (yes / no): ").strip().lower()
    if again not in ("yes", "y"):
        print("\n👋 Goodbye!\n")
        break
    print()
