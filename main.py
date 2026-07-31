import json
import argparse
from orchestrator import orchestrator

def main():
    parser = argparse.ArgumentParser(description="Agentic Automotive Inspection & Listing Platform CLI")
    parser.add_argument("--sample", action="store_true", help="Run pipeline on sample inspection report")
    parser.add_argument("--file", type=str, help="Path to custom inspection JSON report")

    args = parser.parse_args()

    target_file = "samples/sample_inspection_report.json"
    if args.file:
        target_file = args.file

    print("==========================================================================")
    print("🚀 Agentic Automotive Inspection & Listing Automation Platform")
    print("==========================================================================")
    print(f"📥 Processing document: {target_file}")

    with open(target_file, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    result = orchestrator.run_pipeline(raw_data)

    print("\n--------------------------------------------------------------------------")
    print("📊 PIPELINE EVALUATION SUMMARY")
    print("--------------------------------------------------------------------------")
    print(f"• Report ID:             {result.report_id}")
    print(f"• Overall Confidence:    {result.overall_confidence_score * 100:.1f}%")
    print(f"• Pipeline Action:       {result.action.value}")
    print(f"• Safety Checks Passed:  {result.safety_checks_passed}")
    if result.flagged_reasons:
        print(f"• Flagged Reasons:       {result.flagged_reasons}")
    
    print("\n--------------------------------------------------------------------------")
    print("💰 MCP VALUATION RESULT")
    print("--------------------------------------------------------------------------")
    print(f"• Estimated Market Value: {result.valuation.estimated_market_value_tl:,.2f} TL".replace(",", "."))
    print(f"• Price Range:            {result.valuation.min_suggested_price_tl:,.2f} TL - {result.valuation.max_suggested_price_tl:,.2f} TL".replace(",", "."))
    print(f"• Deductions:             {result.valuation.deduction_details}")

    print("\n--------------------------------------------------------------------------")
    print("✍️ GENERATED LISTING DRAFT")
    print("--------------------------------------------------------------------------")
    print(f"TITLE:\n{result.listing_draft.title}\n")
    print(f"DESCRIPTION:\n{result.listing_draft.description}\n")
    print(f"SEO TAGS: {result.listing_draft.seo_tags}")
    print("==========================================================================")

if __name__ == "__main__":
    main()
