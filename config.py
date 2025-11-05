"""
============================================
EVENT ATTENDANCE SYSTEM - CONFIGURATION
============================================

QUICK SETUP GUIDE:
1. Go to Google Drive and open event's photo folder
2. Copy the folder ID from the URL:
   https://drive.google.com/drive/folders/1a2b3c4d5e6f7g8h9i0j
                                           ^^^^^^^^^^^^^^^^^^^
                                           Copy this part!
3. Paste it in DRIVE_FOLDER_ID below

4. Go to Google Sheets and open attendance sheet
5. Copy the sheet ID from the URL:
   https://docs.google.com/spreadsheets/d/1x2y3z4a5b6c7d8e9f0g
                                          ^^^^^^^^^^^^^^^^^^^
                                          Copy this part!
6. Paste it in SHEET_ID below

7. For each device, change DEVICE_NAME and ACTION_NAME

============================================
"""

# ==================== EVENT CONFIGURATION ====================
# Change these for each new event

EVENT_NAME = "International Competition 2025"

EVENT_DATES = ["2025-11-14", "2025-11-15", "2025-11-16"]  # Add more dates if needed

# Google Drive folder ID (where participant photos are stored)
# This should be the SUBFOLDER for this specific event
# Example structure:
#   📁 Attendance System
#      ├── 📁 Event 1  ← Use THIS folder's ID
#      ├── 📁 Event 2
#      └── 📁 Event 3
DRIVE_FOLDER_ID = "1bY2S31J_J2yVyK-aip42weFF322V_k8g"

# Google Sheets ID (where attendance records are saved)
SHEET_ID = "1hZYX5XYETmFTGnJWiKDHsAaCiNU_opcwhH94aoja1EU"

# ==================== DEVICE CONFIGURATION ====================
# Change these for each device

# Device identifier (make each device unique)
DEVICE_NAME = "Device-A"  # Examples: Device-A, Device-B, Device-C (Optional)

# What action does this device record?
ACTION_NAME = "Lunch"  # Examples: Attendance, Lunch, Registration, Dinner, etc.

# ==================== GOOGLE SETTINGS ====================

# Google Sheets enabled? (Set to False to use Local Excel only)
GOOGLE_SHEETS_ENABLED = True

# Credentials file (don't change unless you renamed it)
CREDENTIALS_FILE = "credentials.json"

# ==================== LOCAL SETTINGS ====================
# Usually don't need to change these

# Folder names
participants_folder = "participants_photo"
records_folder = "attendence_records"  # Local Excel backup folder

# Face matching settings
match_threshold = 0.35  # Lower = stricter matching (0.3-0.4 recommended)
check_interval = 2  # Check for faces every N seconds

# Image formats
supported_formats = (".png", ".jpg", ".jpeg")

# Success sound (optional)
sound = "Sounds\\success_sound_effect.mp3"
