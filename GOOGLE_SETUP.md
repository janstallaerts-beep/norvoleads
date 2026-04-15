# Google Sheets Setup for Norvo Lead Scraper

Get your leads directly into Google Sheets (downloadable as Excel).

## 📋 Step 1: Create Google Cloud Project

1. Go to https://console.cloud.google.com/
2. Click **"Create Project"**
3. Name it: `norvo-leads`
4. Click **Create**

Wait 1-2 minutes for the project to be created.

## 🔑 Step 2: Enable Google Sheets API

1. In Google Cloud Console, search for **"Google Sheets API"**
2. Click on it
3. Click **Enable**

Same for **Google Drive API**:
1. Search **"Google Drive API"**
2. Click **Enable**

## 👤 Step 3: Create Service Account

1. Go to **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **Service Account**
3. Fill in:
   - Service account name: `norvo-scraper`
   - Description: `Lead scraper for Norvo CRM`
4. Click **Create**
5. Click **Continue** (skip optional steps)
6. Click **Create Key**
   - Key type: **JSON**
   - This downloads a file!

## 💾 Step 4: Add Credentials to Your Project

1. Move the downloaded JSON file to your `norvo-lead-scraper` folder
2. Rename it to: **`credentials.json`**

Your folder should now have:
```
norvo-lead-scraper/
├── credentials.json        ← Google Cloud credentials
├── .env                    ← Anthropic API key
└── ... other files
```

## 👁️ Step 5: Share Permission (Optional but Recommended)

If you want the sheet automatically shared with your email:

1. Edit `.env` and add:
   ```
   USER_EMAIL=your-email@gmail.com
   ```

2. In Google Cloud Console:
   - Go to the Service Account you created
   - Copy the email (looks like: `norvo-scraper@project-id.iam.gserviceaccount.com`)
   - Save it for reference

## 🚀 Step 6: Run with Google Sheets

```bash
python run.py --google-sheets
```

Output:
```
🚀 Norvo Lead Scraper Agent Started
🔍 Scraping leads for Vlaanderen...
📊 Processing X leads...
✅ Uploaded 10 leads to Google Sheet
📊 Sheet URL: https://docs.google.com/spreadsheets/d/xxxxx
```

## 💻 Download as Excel

The leads are now in a Google Sheet. To download as Excel:

1. Open the sheet (link in output)
2. **File** → **Download** → **Microsoft Excel**

Done! 📥

## 🔒 Security Notes

- **credentials.json** contains your Google Cloud keys
- **NEVER commit it to GitHub** (it's in `.gitignore`)
- **NEVER share it** publicly
- Keep it private!

If compromised, delete the key in Google Cloud Console and create a new one.

## 🆘 Troubleshooting

**"credentials.json not found"**
- Make sure the file is in the project folder
- Check spelling: `credentials.json` (exact case)

**"Permission denied"**
- Make sure Google Sheets API is enabled
- Make sure Google Drive API is enabled
- Check service account has "Editor" role

**"Sheet not found"**
- First run creates a new sheet called "Norvo Leads"
- Check your Google Drive for it

## 🎯 Workflow

```bash
# Step 1: Scrape & qualify
python run.py --limit 50 --google-sheets

# Step 2: Opens in Google Sheets instantly
# (Link printed in terminal)

# Step 3: Review leads in browser or download Excel

# Step 4: Contact leads directly from sheet
```

## 📊 What You Get

Google Sheet with columns:
- Company Name
- Category (dakwerker, etc.)
- Address
- Phone
- Email
- Score (1-10)
- Reason (why they're qualified)
- Message (ready to copy-paste)
- Status (Ready to contact / No message)

Perfect for your sales team! ✅

## 🔄 Updating Existing Sheet

Run again with same command - it will:
1. Use existing "Norvo Leads" sheet
2. Clear old data
3. Upload new leads

So you always have fresh data.

## 💡 Pro Tips

**Organize by score:**
1. Open the sheet
2. Data → Create a filter
3. Filter Score column (show 7+)

**Add notes:**
1. Add a "Notes" column
2. Type your follow-up notes
3. Google Sheets syncs in real-time

**Share with team:**
1. Click **Share** button
2. Add team emails
3. Everyone can see leads in real-time

---

Ready? Run:
```bash
python run.py --google-sheets
```
