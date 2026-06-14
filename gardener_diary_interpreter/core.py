from collections import defaultdict
import re

class DiaryInterpreter:
    def __init__(self):
        self.plant_issues = {
            "yellow leaves": "Nutrient deficiency or overwatering",
            "brown spots": "Fungal disease or pest infestation",
            "wilting": "Underwatering or root rot",
            "pests": "Identify specific pests and treat accordingly",
            "slow growth": "Insufficient light, nutrients, or poor soil",
            "leaf drop": "Stress from temperature changes, watering issues, or pests"
        }
        self.care_actions = {
            "watered": "Watering",
            "fertilized": "Fertilizing",
            "pruned": "Pruning",
            "repotted": "Repotting",
            "treated for pests": "Pest Treatment"
        }

    def analyze_entry(self, entry):
        entry_lower = entry.lower()
        identified_issues = self.identify_issues(entry_lower)
        care_patterns = self.extract_care_patterns(entry_lower)
        return {
            "identified_issues": identified_issues,
            "historical_care": care_patterns
        }

    def identify_issues(self, text):
        found_issues = []
        for issue, suggestion in self.plant_issues.items():
            if issue in text:
                found_issues.append({"issue": issue, "suggestion": suggestion})
        return found_issues

    def extract_care_patterns(self, text):
        patterns = defaultdict(list)
        for action, category in self.care_actions.items():
            if action in text:
                # Simple pattern: find dates near actions
                matches = re.findall(r'(\d{4}-\d{2}-\d{2})', text)
                for date_str in matches:
                    if date_str in text:
                        patterns[category].append(date_str)
        return dict(patterns)

    def suggest_treatment(self, analysis_result):
        suggestions = []
        if analysis_result["identified_issues"]:
            suggestions.append("Based on identified issues:")
            for issue_data in analysis_result["identified_issues"]:
                suggestions.append(f"- {issue_data['issue'].capitalize()}: {issue_data['suggestion']}")
        
        if analysis_result["historical_care"]:
            suggestions.append("\nHistorical care patterns suggest:")
            for care_type, dates in analysis_result["historical_care"].items():
                suggestions.append(f"- {care_type}: Performed on {', '.join(dates)}")
        
        if not suggestions:
            return "No specific issues or care patterns identified in this entry."
        return "\n".join(suggestions)
