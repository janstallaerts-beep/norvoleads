# 🚀 Norvo Lead Scraper - START HERE

Your AI-powered lead scraper that exports directly to **Google Sheets** (Excel).

## ⚡ 10-Minute Setup

### Step 1: Google Cloud Setup (5 min)
Follow: [GOOGLE_SETUP.md](GOOGLE_SETUP.md)

This creates:
- Google Cloud project
- Service account credentials
- `credentials.json` file (place in this folder)

### Step 2: Install Dependencies (2 min)
```bash
pip install -r requirements.txt
```

### Step 3: Add Anthropic API Key (1 min)
Edit `.env`:
```
ANTHROPIC_API_KEY=sk-ant-xxxxxx
```

### Step 4: Run! (2 min)
```bash
python run.py --google-sheets
```

Output:
```
✅ Uploaded 5 leads to Google Sheets
📊 Sheet URL: https://docs.google.com/spreadsheets/d/xxxxx
```

Done! 🎉

## 📊 What You Get

Leads in Google Sheet with:
- Company name
- Category (dakwerker, etc.)
- Address
- Phone & Email
- Score (1-10)
- Reason (why they're good)
- **Message** (ready to copy-paste!)
- Status

**Download as Excel anytime!** 📥

## 🎯 Common Commands

```bash
# 5 leads (default)
python run.py --google-sheets

# 20 leads
python run.py --limit 20 --google-sheets

# Different region
python run.py --region Brussel --limit 30 --google-sheets

# Only high quality (score 7+)
python run.py --min-score 7 --google-sheets

# Skip messages (faster)
python run.py --limit 50 --no-message --google-sheets
```

## 📋 Workflow

1. **Scrape**: `python run.py --google-sheets`
2. **Review**: Opens Google Sheet (check the URL output)
3. **Contact**: Copy messages from sheet, send via WhatsApp/email
4. **Track**: Add notes in Google Sheet
5. **Repeat**: Run again to get fresh leads

## 💰 Costs

- **Anthropic Haiku**: ~$0.0003 per lead
- **Google Sheets**: Free (up to 5M cells)
- **Total for 100 leads**: ~$0.03 ✅

## 🆘 Help

**Setup issues?** → [GOOGLE_SETUP.md](GOOGLE_SETUP.md)

**Usage questions?** → [QUICKSTART.md](QUICKSTART.md)

**Full documentation** → [README.md](README.md)

## ✅ Checklist

- [ ] Created Google Cloud project
- [ ] Downloaded credentials.json
- [ ] Moved credentials.json to this folder
- [ ] Installed dependencies (`pip install -r requirements.txt`)
- [ ] Added Anthropic API key to .env
- [ ] Ran: `python run.py --google-sheets`
- [ ] Got a Google Sheet URL
- [ ] Downloaded leads as Excel

Ready to scale! 🚀
