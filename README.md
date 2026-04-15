# Norvo Lead Scraper Agent

AI-powered lead scraper for Belgian construction/renovation businesses. Automatically scrapes leads, qualifies them with Claude Haiku, and generates personalized contact messages.

## Features

✅ **Scrape leads** from Google Maps & Belgian directories  
✅ **Qualify leads** (1-10 score + reason)  
✅ **Generate messages** in Dutch (WhatsApp/email ready)  
✅ **Real-time output** as processing happens  
✅ **Export results** to JSON  

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set API Key
Edit `.env` and add your Claude API key:
```
ANTHROPIC_API_KEY=sk-ant-...
```

Get your key: https://console.anthropic.com/

### 3. Run Agent
```bash
python agent.py
```

## Output Example

```
🔍 Scraping leads for Vlaanderen...
   → Dakwerkers
   → Schrijnwerkers
   ...

📊 Processing 10 leads...

[1/10] DakWorks Vlaanderen
   📍 Antwerpen, Vlaanderen
   📱 +32494123456 | 📧 info@dakworks.be
   ⭐ Score: 9/10
   💡 Reason: Established dakwerker company with complete contact info
   ✉️ Message: Hallo DakWorks team! Ik ben van Norvo CRM...

✅ Exported 10 leads to leads_export.json
```

## Configuration

Edit `agent.py` to customize:
- **Region**: Change `region="Vlaanderen"` to "Wallonië" or "Brussel"
- **Categories**: Edit `self.categories` list
- **Lead limit**: Adjust `limit=5` parameter
- **Quality threshold**: Change scoring logic in `qualifier.py`

## Next Steps

1. **Implement real scraping**: Replace Google Maps mock data with:
   - Google Maps API (recommended, official)
   - Selenium for dynamic scraping
   - Directory APIs (gaia.be, vand.be)

2. **Add CRM integration**: Push qualified leads directly to Norvo CRM

3. **Schedule runs**: Use cron to run daily/weekly

## Cost

- Haiku pricing: ~$0.08 per 1M input tokens
- Estimated cost per 100 leads: <$0.10
- **Total budget <$1**: Achievable with ~1000 leads

## Architecture

```
agent.py (main orchestrator)
├── scraper.py (Google Maps + directories)
└── qualifier.py (Claude Haiku qualification + messages)
```

## Support

For questions about the lead scraper, check the code comments or modify prompts in `qualifier.py`.
