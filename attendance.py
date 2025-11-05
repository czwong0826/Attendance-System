import pandas as pd
import os
from datetime import datetime
from config import records_folder, sound, GOOGLE_SHEETS_ENABLED
from playsound import playsound
import google_sheets  # NEW IMPORT


def create_todays_file():
    # Get date today and action as filename
    from config import ACTION_NAME
    today = datetime.now().strftime("%Y-%m-%d")
    file_path = os.path.join(records_folder, f"{today}_{ACTION_NAME}.xlsx")
    
    # Check if file already exists
    if not os.path.exists(file_path):
        # If not, create new Excel file with column headers
        new_file = pd.DataFrame(columns=["Name", "Date", "Time"])
        new_file.to_excel(file_path, index=False)
    
    return file_path


def save_attendance(person_name, excel_file_path):
    # Read existing records
    records = pd.read_excel(excel_file_path)
    
    # Get current date and time
    now = datetime.now()
    today_date = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%H:%M:%S")

    # Check if person already signed in today (check both Excel and Google Sheets)
    already_signed_excel = ((records["Name"] == person_name) & (records["Date"] == today_date)).any()
    
    # Also check Google Sheets if enabled
    already_signed_sheets = False
    if GOOGLE_SHEETS_ENABLED:
        already_signed_sheets = google_sheets.check_if_recorded_today(person_name)
    
    already_signed = already_signed_excel or already_signed_sheets
    
    if not already_signed:
        from config import DEVICE_NAME
        # Add new record to Excel
        new_record = {"Name": person_name, "Date": today_date, "Time": current_time, "From Which Device":DEVICE_NAME}
        records = pd.concat([records, pd.DataFrame([new_record])], ignore_index=True)
        
        # Save to Excel
        try:
            records.to_excel(excel_file_path, index=False)
        except PermissionError:
            print(f"❌ Cannot save - Excel file is open! Close {excel_file_path}", flush=True)
            return False
        except Exception as e:
            print(f"❌ Error saving attendance: {e}", flush=True)
            return False
        
        # Save to Google Sheets (NEW!)
        if GOOGLE_SHEETS_ENABLED:
            google_sheets.save_to_sheet(person_name, already_signed=False)
        
        # Play success sound
        sound_path = os.path.join(os.getcwd(), sound)
        if os.path.exists(sound_path):
            try:
                playsound(sound_path)
            except Exception as e:
                print(f"Could not play sound: {e}", flush=True)
        else:
            print(f"Sound file not found: {sound_path}", flush=True)
        
        print(f"✅\033[33m {person_name} signed in at {current_time} \033[0m", flush=True)
        return True
    
    else:
        print(f"\033[34m {person_name} already signed in today \033[0m", flush=True)
        
        # Still try to sync to sheets if it was only in Excel
        if GOOGLE_SHEETS_ENABLED and already_signed_excel and not already_signed_sheets:
            google_sheets.save_to_sheet(person_name, already_signed=False)
        
        return False