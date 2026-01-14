from typing import List, Dict, Any
import math


class ScoringEngine:
    def __init__(self):
        pass

    def process(self, predictions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        if not isinstance(predictions, list):
            raise TypeError("predictions must be a list")

        sector_groups = {}

        for p in predictions:
            self._validate_input(p)
            sector_groups.setdefault(p["sector"], []).append(p)

        sector_stats = {}
        for sector, items in sector_groups.items():
            raw_scores = [i["raw_score"] for i in items]
            if len(raw_scores) == 0:
                sector_stats[sector] = (0.0, 0.0)
                continue

            mean = sum(raw_scores) / len(raw_scores)
            variance = sum((x - mean) ** 2 for x in raw_scores) / len(raw_scores)
            stddev = math.sqrt(variance)
            sector_stats[sector] = (mean, stddev)

        results = []

        for p in predictions:
            sector_mean, sector_stddev = sector_stats[p["sector"]]

            if sector_stddev == 0:
                normalized_score = 0.0
            else:
                normalized_score = (p["raw_score"] - sector_mean) / sector_stddev

            adjusted_score = normalized_score * p["confidence"]

            excluded = False
            exclusion_reason = None

            if p["confidence"] < 0.3:
                excluded = True
                exclusion_reason = "confidence < 0.3"
            elif abs(normalized_score) < 0.5:
                excluded = True
                exclusion_reason = "abs(normalized_score) < 0.5"

            final_score = adjusted_score

            if final_score < -3.0:
                final_score = -3.0
            elif final_score > 3.0:
                final_score = 3.0

            results.append({
                "ticker": p["ticker"],
                "final_score": final_score,
                "sector": p["sector"],
                "excluded": excluded,
                "exclusion_reason": exclusion_reason
            })

        return results

    def _validate_input(self, p: Dict[str, Any]):
        required_keys = {"ticker", "raw_score", "confidence", "sector"}
        if not required_keys.issubset(p.keys()):
            raise ValueError("Invalid input schema")

        if not isinstance(p["ticker"], str):
            raise TypeError("ticker must be string")
        if not isinstance(p["raw_score"], (int, float)):
            raise TypeError("raw_score must be float")
        if not isinstance(p["confidence"], (int, float)):
            raise TypeError("confidence must be float")
        if not (0.0 <= p["confidence"] <= 1.0):
            raise ValueError("confidence out of bounds")
        if not isinstance(p["sector"], str):
            raise TypeError("sector must be string")
