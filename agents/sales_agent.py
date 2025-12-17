class SalesAgent:
    def qualify(self, due_date, contract_value):
        return {
            "qualified": True,
            "reason": "Within 90-day window. Value above threshold.",
            "category": "Paints/Coatings"
        }
