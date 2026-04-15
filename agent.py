#!/usr/bin/env python3
"""
Norvo Lead Scraper Agent
Scrapes leads for Belgian construction/renovation businesses
Qualifies them with Claude Haiku + generates contact messages
"""

import os
import json
from typing import Optional
from dotenv import load_dotenv
from anthropic import Anthropic
from scraper import LeadScraper
from qualifier import LeadQualifier

load_dotenv()

class NorvoLeadAgent:
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not set in .env")

        self.client = Anthropic()
        self.scraper = LeadScraper()
        self.qualifier = LeadQualifier(self.client)

        # Categories we target
        self.categories = [
            "dakwerkers",
            "schrijnwerkers",
            "ramen en deuren",
            "renovatiebedrijven",
            "aannemers"
        ]

    def scrape_leads(self, region: str = "Vlaanderen", limit: int = 5):
        """Scrape leads from multiple sources"""
        print(f"\n[SCRAPING] Scraping leads for {region}...")
        all_leads = []

        for category in self.categories:
            print(f"   > {category.title()}")
            leads = self.scraper.scrape_category(category, region, limit)
            all_leads.extend(leads)

        return all_leads

    def process_leads(self, leads: list):
        """Process leads: qualify + generate messages"""
        print(f"\n[PROCESSING] Processing {len(leads)} leads...\n")
        print("=" * 80)

        results = []
        for i, lead in enumerate(leads, 1):
            print(f"\n[{i}/{len(leads)}] {lead['name']}")
            print(f"   Address: {lead.get('address', 'N/A')}")
            print(f"   Phone: {lead.get('phone', 'N/A')} | Email: {lead.get('email', 'N/A')}")

            # Qualify with Haiku
            qualification = self.qualifier.qualify_lead(lead)

            print(f"   Score: {qualification['score']}/10")
            print(f"   Reason: {qualification['reason']}")

            # Generate message
            if qualification['score'] >= 6:
                message = self.qualifier.generate_message(lead, qualification['reason'])
                print(f"   Message:\n   {message[:150]}...")
                qualification['message'] = message
            else:
                print(f"   (Skipping message - low score)")
                qualification['message'] = None

            results.append({
                'lead': lead,
                'qualification': qualification
            })

            print("-" * 80)

        return results

    def export_results(self, results: list, filename: str = "leads_export.json"):
        """Export qualified leads"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)

        print(f"\n[OK] Exported {len(results)} leads to {filename}")

    def run(self, region: str = "Vlaanderen", limit: int = 5):
        """Run full pipeline"""
        print("\n[START] Norvo Lead Scraper Agent Started")
        print(f"   Target: {', '.join(self.categories)}")
        print(f"   Region: {region}")

        # Scrape
        leads = self.scrape_leads(region, limit)

        if not leads:
            print("[ERROR] No leads found")
            return

        # Process
        results = self.process_leads(leads)

        # Export
        self.export_results(results)

        # Summary
        high_score = sum(1 for r in results if r['qualification']['score'] >= 7)
        print(f"\n[SUMMARY]")
        print(f"   Total leads: {len(results)}")
        print(f"   High quality (7+): {high_score}")
        print(f"   Ready to contact: {sum(1 for r in results if r['qualification'].get('message'))}")

if __name__ == "__main__":
    agent = NorvoLeadAgent()
    agent.run(region="Vlaanderen", limit=5)
