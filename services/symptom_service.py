class SymptomService:
    def __init__(self, symptoms_config):
        self.conditions = symptoms_config.get("conditions", {})

    def all_symptoms(self):
        symptoms = set()
        for data in self.conditions.values():
            symptoms.update(data.get("symptoms", []))
        return sorted(symptoms)

    def analyze(self, selected_symptoms):
        selected = set(selected_symptoms)
        results = []
        for condition, data in self.conditions.items():
            matched = sorted(selected.intersection(set(data.get("symptoms", []))))
            if matched:
                total = max(len(data.get("symptoms", [])), 1)
                results.append({
                    "condition": condition,
                    "severity": data.get("severity", "Unknown"),
                    "matched_symptoms": matched,
                    "match_count": len(matched),
                    "score": round(len(matched) / total, 3),
                    "advice": data.get("advice", "Consult a qualified doctor."),
                })
        rank = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}
        results.sort(key=lambda x: (rank.get(x["severity"], 0), x["score"]), reverse=True)
        return results
