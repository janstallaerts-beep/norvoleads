"""
Google Sheets integration for Norvo Lead Scraper
Uploads qualified leads directly to a Google Sheet
"""

import os
import json
from typing import List, Dict
from google.oauth2.service_account import Credentials
from google.auth.transport.requests import Request
import gspread

class GoogleSheetsExporter:
    def __init__(self, credentials_file: str = "credentials.json"):
        """
        Initialize Google Sheets connection
        credentials_file: Path to Google Cloud service account JSON
        """
        if not os.path.exists(credentials_file):
            raise FileNotFoundError(
                f"Credentials file not found: {credentials_file}\n"
                "See GOOGLE_SETUP.md for how to set up Google Cloud"
            )

        self.credentials_file = credentials_file
        self.client = self._authenticate()
        self.spreadsheet = None

    def _authenticate(self):
        """Authenticate with Google Sheets API"""
        scope = ['https://www.googleapis.com/auth/spreadsheets',
                 'https://www.googleapis.com/auth/drive']

        credentials = Credentials.from_service_account_file(
            self.credentials_file, scopes=scope
        )

        return gspread.authorize(credentials)

    def create_or_get_sheet(self, title: str = "Norvo Leads") -> gspread.Spreadsheet:
        """Create new sheet or get existing one"""
        try:
            # Try to find existing sheet
            self.spreadsheet = self.client.open(title)
            print(f"✅ Using existing sheet: {title}")
            return self.spreadsheet
        except gspread.SpreadsheetNotFound:
            # Create new sheet
            self.spreadsheet = self.client.create(title)
            print(f"✅ Created new sheet: {title}")

            # Share with user (make sure they can edit)
            self.spreadsheet.share(
                os.getenv("USER_EMAIL", ""),
                perm_type="user",
                role="owner"
            )
            return self.spreadsheet

    def upload_leads(self, results: List[Dict], sheet_name: str = "Leads"):
        """Upload leads to Google Sheet"""
        if not self.spreadsheet:
            raise ValueError("Sheet not initialized. Call create_or_get_sheet first.")

        # Get or create worksheet
        try:
            worksheet = self.spreadsheet.worksheet(sheet_name)
            # Clear existing data
            worksheet.clear()
        except gspread.WorksheetNotFound:
            worksheet = self.spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=10)

        # Prepare data
        headers = [
            "Company Name",
            "Category",
            "Address",
            "Phone",
            "Email",
            "Score",
            "Reason",
            "Message",
            "Status"
        ]

        rows = [headers]

        for result in results:
            lead = result['lead']
            qual = result['qualification']

            rows.append([
                lead.get('name', ''),
                lead.get('category', ''),
                lead.get('address', ''),
                lead.get('phone', ''),
                lead.get('email', ''),
                qual.get('score', ''),
                qual.get('reason', ''),
                qual.get('message', ''),
                'Ready to contact' if qual.get('message') else 'No message'
            ])

        # Upload to Google Sheets
        worksheet.update('A1', rows)

        print(f"✅ Uploaded {len(results)} leads to Google Sheet")
        print(f"📊 Sheet URL: {self.spreadsheet.url}")

        return self.spreadsheet.url

    def format_sheet(self, sheet_name: str = "Leads"):
        """Add formatting to make sheet nicer"""
        worksheet = self.spreadsheet.worksheet(sheet_name)

        # Bold header row
        worksheet.format('A1:I1', {
            "textFormat": {"bold": True},
            "backgroundColor": {"red": 0.2, "green": 0.2, "blue": 0.2},
            "textFormat": {"foregroundColor": {"red": 1, "green": 1, "blue": 1}},
        })

        # Auto-resize columns
        worksheet.set_column_widths([
            {'index': 0, 'pixel_size': 250},  # Company Name
            {'index': 1, 'pixel_size': 150},  # Category
            {'index': 2, 'pixel_size': 250},  # Address
            {'index': 3, 'pixel_size': 150},  # Phone
            {'index': 4, 'pixel_size': 200},  # Email
            {'index': 5, 'pixel_size': 80},   # Score
            {'index': 6, 'pixel_size': 300},  # Reason
            {'index': 7, 'pixel_size': 400},  # Message
            {'index': 8, 'pixel_size': 150},  # Status
        ])

        print("✅ Formatting applied")

    def get_sheet_url(self) -> str:
        """Get the Google Sheet URL"""
        if not self.spreadsheet:
            return None
        return self.spreadsheet.url
