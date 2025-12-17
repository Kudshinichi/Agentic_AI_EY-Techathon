import pandas as pd
from utils.specmatch import compute_specmatch

class TechnicalAgent:
    def match_specs(self, extracted_specs, sku_db_path="backend/data/sku_db.csv"):
        sku_db = pd.read_csv(sku_db_path)

        output = []
        for spec in extracted_specs:
            best = compute_specmatch(spec, sku_db)
            output.append(best)

        return output
