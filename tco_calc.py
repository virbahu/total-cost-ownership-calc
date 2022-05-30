import numpy as np

def evaluate_suppliers(suppliers, weights=None):
    """Multi-criteria supplier evaluation and ranking."""
    if weights is None:
        weights = {"cost": 0.25, "quality": 0.25, "delivery": 0.20, "risk": 0.15, "sustainability": 0.15}

    results = []
    for s in suppliers:
        scores = {}
        for criterion, weight in weights.items():
            raw = s.get(criterion, 50)
            if criterion in ("cost", "risk"):
                scores[criterion] = round((100 - raw) / 100 * weight * 100, 1)
            else:
                scores[criterion] = round(raw / 100 * weight * 100, 1)
        total = sum(scores.values())
        grade = "A" if total >= 80 else "B" if total >= 65 else "C" if total >= 50 else "D"
        results.append({"supplier": s["name"], "total_score": round(total, 1), "grade": grade, "scores": scores})

    return sorted(results, key=lambda x: -x["total_score"])

def calculate_tco(purchase, shipping, duty_pct, quality_cost, lead_time_cost, risk_premium=0):
    """Total cost of ownership calculation."""
    landed = purchase * (1 + duty_pct) + shipping
    total = landed + quality_cost + lead_time_cost + risk_premium
    return {"purchase": purchase, "landed": round(landed, 2), "tco": round(total, 2),
            "hidden_cost_pct": round((total - purchase) / purchase * 100, 1)}

if __name__ == "__main__":
    suppliers = [
        {"name": "Supplier-A", "cost": 30, "quality": 92, "delivery": 95, "risk": 20, "sustainability": 80},
        {"name": "Supplier-B", "cost": 45, "quality": 88, "delivery": 85, "risk": 35, "sustainability": 65},
        {"name": "Supplier-C", "cost": 25, "quality": 95, "delivery": 90, "risk": 15, "sustainability": 85},
    ]
    for r in evaluate_suppliers(suppliers):
        print(f"{r['supplier']}: {r['grade']} ({r['total_score']})")

    print("\nTCO Analysis:")
    print(calculate_tco(10.00, 2.50, 0.25, 0.80, 0.50, 0.30))
