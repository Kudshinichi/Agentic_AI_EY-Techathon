import pandas as pd

class PricingAgent:
    def generate_quote(self, specmatch_results, price_table_path="backend/data/pricing_table.csv"):
        price_db = pd.read_csv(price_table_path)

        rows = []
        grand_total = 0

        for item in specmatch_results:
            sku = item["recommended_sku"]
            qty = item["estimated_qty"]

            row = price_db[price_db["SKU"] == sku].iloc[0]

            unit_price = row["UnitPrice"]
            test_cost = row["TestCost"]

            total = qty * unit_price + test_cost
            grand_total += total

            rows.append({
                "item": item["item"],
                "sku": sku,
                "qty": qty,
                "unit_price": unit_price,
                "test_cost": test_cost,
                "line_total": total
            })

        return {
            "rows": rows,
            "grand_total": grand_total
        }
