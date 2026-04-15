# Norvo Lead Scraper - Quick Start Guide

## ⚡ Setup (5 minutes)

### 1. Get Anthropic API Key
Go to https://console.anthropic.com/ and create an API key

### 2. Edit .env
```bash
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxx
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Basic - Scrape 5 leads in Vlaanderen
```bash
python run.py
```

### Custom Region
```bash
# Brussels
python run.py --region Brussel

# Wallonia
python run.py --region Wallonië
```

### More Leads
```bash
# Get 20 leads instead of 5
python run.py --limit 20

# Get 50 leads in Brussels
python run.py --region Brussel --limit 50
```

### Specific Categories
```bash
# Only dakwerkers and schrijnwerkers
python run.py --categories dakwerkers schrijnwerkers

# Only renovatiebedrijven
python run.py --categories renovatiebedrijven
```

### Quality Filtering
```bash
# Only show leads with score 7+
python run.py --min-score 7

# Only score 8+
python run.py --min-score 8
```

### Faster Processing (Skip Messages)
```bash
# Scrape & qualify only (no message generation)
python run.py --limit 50 --no-message
```

### Test Setup First
```bash
python run.py --test
```

### Windows Batch File
```bash
# Just double-click norvo.bat
norvo.bat

# Or with arguments
norvo.bat --limit 20 --region Brussel
```

## 📊 Output Format

```
[1/10] Dakwerken Bouwens
   📍 Antwerpen, Vlaanderen
   📱 +32494123456 | 📧 info@dakwerken.be
   ⭐ Score: 9/10
   💡 Reason: Established company with complete contact info
   ✉️ Message: Hallo Dakwerken Bouwens team! Ik ben van...
```

## 💾 Export File

All results exported to `leads_export.json`:
```json
[
  {
    "lead": {
      "name": "Dakwerken Bouwens",
      "category": "dakwerkers",
      "address": "Antwerpen",
      "phone": "+32494123456",
      "email": "info@dakwerken.be"
    },
    "qualification": {
      "score": 9,
      "reason": "Established company...",
      "message": "Hallo Dakwerken... [ready to copy-paste]"
    }
  }
]
```

## 💰 Costs

- **5 leads**: ~$0.01
- **50 leads**: ~$0.10
- **500 leads**: ~$1.00

Using Claude Haiku = super cheap ✅

## 🔧 Advanced

Edit `config.json` to customize:
- Default region/limit
- Score threshold
- Categories
- Message tone

## 🆘 Troubleshooting

**"ANTHROPIC_API_KEY not set"**
- Edit .env and add your key

**"No leads found"**
- Check your internet connection
- Try different region
- Try different categories

**"API rate limit"**
- Reduce --limit
- Wait a few minutes
- Use --no-message for faster processing

## 📝 Next Steps

1. **Test it**: `python run.py`
2. **Get real leads**: `python run.py --limit 20`
3. **Export & contact**: Open `leads_export.json`
4. **Scale up**: Run daily with cron job

## 🎯 Example Workflows

### Morning Routine (Daily)
```bash
python run.py --region Vlaanderen --limit 30 --min-score 7
```
Takes ~2 min, exports qualified leads to contact.

### Market Research
```bash
python run.py --limit 100 --no-message
# Analyze trends in leads_export.json
```

### Regional Expansion
```bash
python run.py --region Wallonië --limit 50
python run.py --region Brussel --limit 20
```

## 📞 Contact Messages

Each qualified lead gets a personalized Dutch message like:

> Hallo [Company Name],
>
> Ik ben van Norvo CRM, en ik zag dat jullie een [category] bedrijf zijn in [region]. We helpen bedrijven als de jouwe met lead generation en klantenmanagement.
>
> Zin voor een kort gesprek?

Ready to copy-paste to WhatsApp, email, or SMS! ✉️

---

**Questions?** Check README.md or look at the code comments.

Happy prospecting! 🚀
