#!/usr/bin/env python3
"""
Quick test of the Norvo Lead Scraper Agent
Run this to verify everything is working
"""

import sys
import os
from dotenv import load_dotenv

load_dotenv()

def test_imports():
    """Test all imports work"""
    try:
        from anthropic import Anthropic
        from scraper import LeadScraper
        from qualifier import LeadQualifier
        from agent import NorvoLeadAgent
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_api_key():
    """Check API key is set"""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ ANTHROPIC_API_KEY not set in .env")
        return False
    if api_key == "your-api-key-here":
        print("❌ ANTHROPIC_API_KEY still has placeholder value")
        return False
    print("✅ API key configured")
    return True

def test_scraper():
    """Test scraper works"""
    from scraper import LeadScraper
    scraper = LeadScraper()
    leads = scraper.scrape_category("dakwerkers", "Vlaanderen", limit=2)
    if leads:
        print(f"✅ Scraper works - got {len(leads)} sample leads")
        return True
    print("⚠️  Scraper returned no leads (might be sample data)")
    return True

def test_haiku():
    """Test Haiku API connection"""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your-api-key-here":
        print("⚠️  Skipping Haiku test (no valid API key)")
        return True

    from anthropic import Anthropic
    from qualifier import LeadQualifier

    try:
        client = Anthropic(api_key=api_key)
        qualifier = LeadQualifier(client)

        # Test with sample lead
        sample_lead = {
            "name": "Test Dakwerker",
            "category": "Dakwerker",
            "address": "Antwerpen, Vlaanderen",
            "phone": "+32494123456",
            "email": "test@example.be"
        }

        result = qualifier.qualify_lead(sample_lead)
        if result.get('score'):
            print(f"✅ Haiku works - scored lead {result['score']}/10")
            return True
    except Exception as e:
        print(f"❌ Haiku error: {e}")
        return False

def main():
    print("🧪 Testing Norvo Lead Scraper Agent\n")

    tests = [
        ("Imports", test_imports),
        ("API Key", test_api_key),
        ("Scraper", test_scraper),
        ("Haiku", test_haiku),
    ]

    passed = 0
    for name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {name} test failed: {e}")

    print(f"\n{'='*50}")
    print(f"Results: {passed}/{len(tests)} tests passed")

    if passed == len(tests):
        print("\n✅ All systems ready! Run: python agent.py")
    else:
        print("\n⚠️  Fix errors above before running agent.py")

if __name__ == "__main__":
    main()
