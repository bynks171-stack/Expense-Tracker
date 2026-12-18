class Categorizer:
    RULES = {
        "Groceries": ("tesco", "aldi", "lidl", "sainsbury", "asda", "morrisons"),
        "Transport": ("uber", "trainline", "national rail", "tfl", "petrol", "shell"),
        "Food & Drink": ("restaurant", "cafe", "coffee", "deliveroo", "just eat"),
        "Bills": ("electric", "water", "council tax", "broadband", "vodafone"),
        "Shopping": ("amazon", "primark", "ebay"),
        "Entertainment": ("netflix", "spotify", "cinema"),
    }

    def categorise(self, description: str, amount=None) -> str:
        if amount is not None and amount > 0:
            return "Income"

        text = description.casefold()

        for category, keywords in self.RULES.items():
            if any(keyword in text for keyword in keywords):
                return category

        return "Other"
