"""
Lead qualification for Norvo CRM
Targets KMO's with professional, established work
"""

import json
import re
from typing import Dict
from anthropic import Anthropic

class LeadQualifier:
    def __init__(self, client: Anthropic):
        self.client = client
        self.cache = {}

    def qualify_lead(self, lead: Dict) -> Dict:
        """
        Score a lead for Norvo CRM fit
        Target: KMO's with good work (professional, established)
        NO API CALLS = Maximum cost savings!
        """

        cache_key = f"{lead.get('name')}|{lead.get('email')}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        phone = lead.get('phone', '').strip()
        email = lead.get('email', '').strip()
        name = lead.get('name', '').strip()
        address = lead.get('address', '').strip()

        # HARD FILTERS - No API, just local logic

        # Must have BOTH phone + email (serious business)
        if not phone or not email:
            result = {'score': 3, 'reason': 'Incomplete contact info'}
            self.cache[cache_key] = result
            return result

        # Business name quality check
        if not name or len(name) < 5:
            result = {'score': 2, 'reason': 'Invalid business name'}
            self.cache[cache_key] = result
            return result

        # Reject obvious non-businesses
        if any(x in name.lower() for x in ['test', 'demo', 'sample', 'xxx', 'aaa']):
            result = {'score': 1, 'reason': 'Appears to be test data'}
            self.cache[cache_key] = result
            return result

        # SMART SCORING - Professional KMO indicators
        score = 5

        # Good signals (professional business)
        if len(name) > 12:  # Real business name, not short
            score += 1.5
        if len(name) > 20:  # Very established sounding
            score += 0.5

        # Professional domain email (not gmail/hotmail)
        if '@' in email:
            domain = email.split('@')[1].lower()
            if domain not in ['gmail.com', 'hotmail.com', 'yahoo.com', 'outlook.com']:
                score += 1.5  # Company email = serious
            if domain.startswith(name.lower().replace(' ', '')) or name.lower().replace(' ', '') in domain:
                score += 1  # Branded email

        # Belgian phone = local business
        if phone.startswith('+32') or phone.startswith('0032'):
            score += 1

        # Good address = physical location
        if address and len(address) > 10:
            score += 1
            if any(x in address.lower() for x in ['antwerpen', 'brussel', 'gent', 'brugge', 'leuven', 'charleroi', 'liege']):
                score += 0.5

        # Professional indicators in name
        pro_words = ['pro', 'expert', 'solutions', 'services', 'bedrijf', 'bv', 'nv', 'ltd', 'group']
        for word in pro_words:
            if word in name.lower():
                score += 0.5
                break

        # Ensure reasonable range
        score = min(9, max(2, score))

        # Determine result
        if score >= 8:
            reason = "Excellent KMO prospect - professional, established"
        elif score >= 7:
            reason = "Good KMO fit - solid business signals"
        elif score >= 6:
            reason = "Potential KMO - basic professional indicators"
        else:
            reason = "Weak signals - may need verification"

        result = {'score': int(score), 'reason': reason}
        self.cache[cache_key] = result
        return result

    def generate_message(self, lead: Dict, qualification_reason: str) -> str:
        """
        Generate short Dutch WhatsApp message
        SUPER OPTIMIZED: No emojis, minimal tokens
        """

        # Cache common messages
        category = lead.get('category', '').lower()

        # Pre-written templates (NO API = FREE!)
        templates = {
            'dakwerker': f"Hoi, we hebben potentiele klanten voor dakwerk in je regio via Norvo. Interesse in meer info?",
            'schrijnwerker': f"Hallo, we hebben leads voor schrijnwerk in je gebied. Binnenkort meer details. Kan je bereikt worden?",
            'ramen en deuren': f"Hoi, potentiele ramen/deurenklanten gevonden in je regio. Zin in een kort gesprek?",
            'renovatiebedrijf': f"Hallo, we hebben renovatieprojecten voor je gebied. Kan je morgen even bellen?",
            'aannemer': f"Hoi, leads voor bouwwerk in je regio. Interesse in gratis demo van Norvo CRM?"
        }

        # Use template or generic
        for key in templates:
            if key in category:
                return templates[key]

        return f"Hallo, we hebben leads voor {lead.get('category', 'your type')} in je regio. Interesse?"
