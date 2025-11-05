import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
from config import SHEET_ID, CREDENTIALS_FILE, DEVICE_NAME, ACTION_NAME, GOOGLE_SHEETS_ENABLED
import os

# Global variable to store the worksheet connection
worksheet = None

def connect_to_sheet():
    """Connect to Google Sheets - call this once at startup"""
    global worksheet
    
    if not GOOGLE_SHEETS_ENABLED:
        print("📝 Google Sheets is DISABLED - using Excel only")
        return None
    
    try:
        # Check if credentials file exists
        if not os.path.exists(CREDENTIALS_FILE):
            print(f"❌ Error: {CREDENTIALS_FILE} not found!")
            print("   Please download it from Google Cloud Console")
            return None
        
        # Set up credentials
        scope = [
            'https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive'
        ]
        
        creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, scope)
        client = gspread.authorize(creds)
        
        # Open the spreadsheet
        spreadsheet = client.open_by_key(SHEET_ID)
        worksheet = spreadsheet.sheet1  # Use first sheet
        
        print("✅ \033[32mConnected to Google Sheets successfully!\033[0m")
        print(f"   📊 Sheet: {spreadsheet.title}")
        print(f"   📱 Device: {DEVICE_NAME}")
        print(f"   🎯 Action: {ACTION_NAME}")
        return worksheet
        
    except gspread.exceptions.SpreadsheetNotFound:
        print("❌ Error: Spreadsheet not found!")
        print("   Make sure you:")
        print("   1. Shared the sheet with the service account email")
        print("   2. Used the correct SHEET_ID in config.py")
        return None
        
    except Exception as e:
        print(f"❌ Error connecting to Google Sheets: {e}")
        print("   Will use local Excel files only")
        return None


def save_to_sheet(person_name, already_signed=False):
    """Save attendance record to Google Sheets"""
    
    if not GOOGLE_SHEETS_ENABLED or worksheet is None:
        return False
    
    try:
        # Get current date and time
        now = datetime.now()
        current_date = now.strftime("%Y-%m-%d")
        current_time = now.strftime("%H:%M:%S")
        
        # Check if person already signed in today for this action
        if already_signed:
            print(f"   📝 Not adding to sheet - {person_name} already recorded for {ACTION_NAME} today")
            return False
        
        # Prepare new row: Name | Date | Time | Action | Device
        new_row = [person_name, current_date, current_time, ACTION_NAME, DEVICE_NAME]
        
        # Append to sheet
        worksheet.append_row(new_row, value_input_option='RAW')
        
        print(f"   ☁️ \033[32mSynced to Google Sheets: {person_name} - {ACTION_NAME}\033[0m")
        return True
        
    except Exception as e:
        print(f"   ⚠️ Could not sync to Google Sheets: {e}")
        print(f"   📝 (Local Excel backup still saved)")
        return False


def get_todays_count_by_action():
    """Get count of today's records for this specific action"""
    
    if not GOOGLE_SHEETS_ENABLED or worksheet is None:
        return 0
    
    try:
        today = datetime.now().strftime("%Y-%m-%d")
        all_records = worksheet.get_all_records()
        
        # Count today's records for this action only
        count = sum(1 for record in all_records 
                   if record.get('Date') == today 
                   and record.get('Action') == ACTION_NAME)
        
        return count
        
    except Exception as e:
        print(f"⚠️ Could not fetch today's count: {e}")
        return 0


def check_if_recorded_today(person_name):
    """Check if person already recorded this action today"""
    
    if not GOOGLE_SHEETS_ENABLED or worksheet is None:
        return False
    
    try:
        today = datetime.now().strftime("%Y-%m-%d")
        all_records = worksheet.get_all_records()
        
        # Check if this person recorded this action today
        for record in all_records:
            if (record.get('Name') == person_name and 
                record.get('Date') == today and
                record.get('Action') == ACTION_NAME):
                return True
        
        return False
        
    except Exception as e:
        print(f"⚠️ Could not check record status: {e}")
        return False


def get_person_activity_summary(person_name):
    """Get summary of person's activity for today"""
    
    if not GOOGLE_SHEETS_ENABLED or worksheet is None:
        return {}
    
    try:
        today = datetime.now().strftime("%Y-%m-%d")
        all_records = worksheet.get_all_records()
        
        # Get all actions this person did today
        actions_today = {}
        for record in all_records:
            if (record.get('Name') == person_name and 
                record.get('Date') == today):
                action = record.get('Action')
                time = record.get('Time')
                actions_today[action] = time
        
        return actions_today
        
    except Exception as e:
        print(f"⚠️ Could not fetch activity summary: {e}")
        return {}


def get_event_statistics():
    """Get overall event statistics"""
    
    if not GOOGLE_SHEETS_ENABLED or worksheet is None:
        return None
    
    try:
        all_records = worksheet.get_all_records()
        today = datetime.now().strftime("%Y-%m-%d")
        
        stats = {
            'total_records': len(all_records),
            'today_total': sum(1 for r in all_records if r.get('Date') == today),
            'today_attendance': sum(1 for r in all_records 
                                   if r.get('Date') == today and r.get('Action') == 'Attendance'),
            'today_lunch': sum(1 for r in all_records 
                              if r.get('Date') == today and r.get('Action') == 'Lunch'),
            'unique_participants': len(set(r.get('Name') for r in all_records if r.get('Name')))
        }
        
        return stats
        
    except Exception as e:
        print(f"⚠️ Could not fetch statistics: {e}")
        return None