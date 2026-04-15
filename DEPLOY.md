# Deploy to GitHub

## Voor jou (one-time setup):

### 1. Create GitHub repo
Ga naar https://github.com/new en maak aan:
- **Repo name**: `norvo-lead-scraper`
- **Description**: "AI-powered KMO lead scraper for Norvo CRM"
- **Private** or **Public** (jouw keuze)
- Click **Create repository**

### 2. Push code
```bash
cd C:\Users\janst\norvo-lead-scraper
git remote add origin https://github.com/YOUR-USERNAME/norvo-lead-scraper.git
git branch -M main
git push -u origin main
```

Replace `YOUR-USERNAME` met je GitHub username.

### 3. Done!
Je repo is nu online op:
```
https://github.com/YOUR-USERNAME/norvo-lead-scraper
```

---

## Voor anderen (clone & use):

```bash
git clone https://github.com/YOUR-USERNAME/norvo-lead-scraper.git
cd norvo-lead-scraper
pip install -r requirements.txt
# Edit .env with API key
python run.py --limit 50
```

---

## Wat zit erin:

- ✅ `run.py` - Main tool
- ✅ `scraper.py` - Real web scraping (vand.be, pagesblanches.be)
- ✅ `qualifier.py` - Smart KMO filtering (NO API calls = ultra cheap)
- ✅ `agent.py` - Orchestrator
- ✅ `config.json` - Settings
- ✅ Complete docs + examples

---

## Cost efficiency:

- **50 leads**: ~€0.01
- **500 leads**: ~€0.10
- **5000 leads**: ~€1.00

All done locally with zero external costs! 🎉
