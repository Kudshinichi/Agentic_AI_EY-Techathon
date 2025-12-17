import pandas as pd
import difflib

def compute_specmatch(spec, sku_db):
    requirement = spec["requirement"]

    best = None
    best_score = 0

    for _, row in sku_db.iterrows():
        coverage = difflib.SequenceMatcher(None, requirement, row["Attributes"]).ratio()
        closeness = coverage * 0.9
        confidence = 0.8

        final_score = (coverage + closeness + confidence) / 3

        if final_score > best_score:
            best_score = final_score
            best = {
                "item": spec["item"],
                "requirement": requirement,
                "recommended_sku": row["SKU"],
                "coverage": coverage,
                "closeness": closeness,
                "confidence": confidence,
                "final_score": final_score * 100,
                "estimated_qty": spec["estimated_qty"]
            }

    return best
