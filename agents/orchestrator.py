from agents.sales_agent import SalesAgent
from agents.technical_agent import TechnicalAgent
from agents.pricing_agent import PricingAgent
from utils.pdf_parser import extract_specs_from_pdf

def run_orchestration(pdf_path, due_date, contract_value):

    # --- SALES AGENT ---
    sales = SalesAgent().qualify(due_date, contract_value)

    # --- TECHNICAL AGENT ---
    extracted_specs = extract_specs_from_pdf(pdf_path)
    tech_results = TechnicalAgent().match_specs(extracted_specs)

    # --- PRICING AGENT ---
    pricing = PricingAgent().generate_quote(tech_results)

    # Final bundle
    return {
        "sales": sales,
        "specmatch": tech_results,
        "pricing": pricing,
        "status": "Pipeline completed"
    }
