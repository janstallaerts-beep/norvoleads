#!/usr/bin/env python3
"""
Norvo Lead Scraper - Main CLI Tool
Usage: python run.py [options]
"""

import argparse
import sys
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    parser = argparse.ArgumentParser(
        description="Norvo Lead Scraper - AI-powered lead generation for Belgian construction",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py                           # Scrape 5 leads in Vlaanderen
  python run.py --region Brussel --limit 20    # 20 leads in Brussels
  python run.py --test                   # Run tests first
  python run.py --categories dakwerkers schrijnwerkers  # Specific categories only
        """
    )

    parser.add_argument(
        "--region",
        default="Vlaanderen",
        choices=["Vlaanderen", "Wallonië", "Brussel"],
        help="Target region (default: Vlaanderen)"
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        help="Number of leads to scrape (default: 5)"
    )

    parser.add_argument(
        "--categories",
        nargs="+",
        help="Specific categories (default: all 5)"
    )

    parser.add_argument(
        "--min-score",
        type=int,
        default=6,
        help="Only show leads with score >= (default: 6)"
    )

    parser.add_argument(
        "--export",
        default="leads_export.json",
        help="Export filename (default: leads_export.json)"
    )

    parser.add_argument(
        "--test",
        action="store_true",
        help="Run tests before starting"
    )

    parser.add_argument(
        "--no-message",
        action="store_true",
        help="Skip message generation (faster)"
    )

    parser.add_argument(
        "--google-sheets",
        action="store_true",
        help="Upload leads directly to Google Sheets (requires credentials.json)"
    )

    parser.add_argument(
        "--sheet-name",
        default="Norvo Leads",
        help="Google Sheet name (default: Norvo Leads)"
    )

    args = parser.parse_args()

    # Check API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("[ERROR] ANTHROPIC_API_KEY not set")
        print("   Edit .env and add your API key")
        sys.exit(1)

    # Run tests if requested
    if args.test:
        print("[TESTING] Running tests...\n")
        import test_agent
        test_agent.main()
        print("\n")

    # Run agent
    try:
        from agent import NorvoLeadAgent

        agent = NorvoLeadAgent()

        # Override categories if specified
        if args.categories:
            agent.categories = args.categories

        # Scrape
        leads = agent.scrape_leads(args.region, args.limit)

        if not leads:
            print("❌ No leads found")
            sys.exit(1)

        # Process with min score filter
        print(f"\n[PROCESSING] Processing {len(leads)} leads (min score: {args.min_score})...\n")
        print("=" * 80)

        results = []
        skipped = 0

        for i, lead in enumerate(leads, 1):
            print(f"\n[{i}/{len(leads)}] {lead['name']}")
            print(f"   Address: {lead.get('address', 'N/A')}")
            print(f"   Phone: {lead.get('phone', 'N/A')} | Email: {lead.get('email', 'N/A')}")

            # Qualify
            qualification = agent.qualifier.qualify_lead(lead)

            print(f"   Score: {qualification['score']}/10")
            print(f"   Reason: {qualification['reason']}")

            # Filter by min score
            if qualification['score'] < args.min_score:
                print(f"   (Skipped - score below {args.min_score})")
                skipped += 1
                print("-" * 80)
                continue

            # Generate message (optional)
            if not args.no_message and qualification['score'] >= 6:
                message = agent.qualifier.generate_message(lead, qualification['reason'])
                print(f"   Message:\n   {message}")
                qualification['message'] = message
            else:
                qualification['message'] = None

            results.append({
                'lead': lead,
                'qualification': qualification
            })

            print("-" * 80)

        # Summary
        print(f"\n{'='*80}")
        print(f"[SUMMARY]")
        print(f"   Total processed: {len(leads)}")
        print(f"   Qualified leads: {len(results)}")
        print(f"   Skipped (low score): {skipped}")
        high_quality = sum(1 for r in results if r['qualification']['score'] >= 8)
        print(f"   High quality (8+): {high_quality}")
        ready_to_contact = sum(1 for r in results if r['qualification'].get('message'))
        print(f"   Ready to contact: {ready_to_contact}")

        # Export
        if results:
            if args.google_sheets:
                # Upload to Google Sheets
                try:
                    from google_sheets import GoogleSheetsExporter

                    print(f"\n[UPLOADING] Uploading to Google Sheets...")
                    exporter = GoogleSheetsExporter()
                    exporter.create_or_get_sheet(args.sheet_name)
                    sheet_url = exporter.upload_leads(results)
                    exporter.format_sheet()

                    print(f"\n[OK] Done!")
                    print(f"[SHEET] Google Sheet: {sheet_url}")
                    print(f"[INFO] Download as Excel: File > Download > Excel")

                except ImportError:
                    print("\n[ERROR] Google Sheets libraries not installed")
                    print("   Run: pip install -r requirements.txt")
                    sys.exit(1)
                except FileNotFoundError:
                    print("\n[ERROR] credentials.json not found!")
                    print("   See GOOGLE_SETUP.md for setup instructions")
                    sys.exit(1)
            else:
                # Export to JSON
                agent.export_results(results, args.export)
                print(f"\n[OK] Done! Check {args.export} for full details")
        else:
            print(f"\n[WARNING] No qualified leads to export")

    except Exception as e:
        print(f"[ERROR] Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
