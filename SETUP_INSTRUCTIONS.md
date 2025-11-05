# 🚀 Complete Setup Guide - Event Attendance System

## 📋 Table of Contents
1. [Google Cloud Setup](#google-cloud-setup)
2. [Google Drive Setup](#google-drive-setup)
3. [Google Sheets Setup](#google-sheets-setup)
4. [Install Dependencies](#install-dependencies)
5. [Configure Your Event](#configure-your-event)
6. [Setup Multiple Devices](#setup-multiple-devices)
7. [Run the System](#run-the-system)
8. [Troubleshooting](#troubleshooting)

---

## 1️⃣ Google Cloud Setup (One-Time, 15 minutes)

### Step 1.1: Create Google Cloud Project

1. Go to: https://console.cloud.google.com/
2. Click **"Select a Project"** → **"New Project"**
3. Name: `attendance-system`
4. Click **"Create"**
5. Wait for project to be created
6. **Make sure the new project is selected** (check top bar)

### Step 1.2: Enable Required APIs

**Enable Google Sheets API:**
1. Search for "Google Sheets API" in top search bar
2. Click on it
3. Click **"Enable"**

**Enable Google Drive API:**
1. Search for "Google Drive API"
2. Click on it
3. Click **"Enable"**

### Step 1.3: Create Service Account

1. Go to **"Credentials"** (left sidebar or search)
2. Click **"+ CREATE CREDENTIALS"** → **"Service account"**
3. Fill in:
   - Service account name: `attendance-bot`
   - Click **"CREATE AND CONTINUE"**
   - Click **"CONTINUE"** (skip optional steps)
   - Click **"DONE"**

### Step 1.4: Download Credentials

1. Click on the service account email (looks like `attendance-bot@...`)
2. Go to **"KEYS"** tab
3. Click **"ADD KEY"** → **"Create new key"**
4. Select **"JSON"**
5. Click **"CREATE"**
6. File downloads automatically
7. **IMPORTANT:** Rename to `credentials.json`
8. Move to your project folder

### Step 1.5: Get Service Account Email

Open `credentials.json` and find this line:
```json
"client_email": "attendance-bot@your-project.iam.gserviceaccount.com"
```
**Copy this email** - you'll need it soon!

---

## 2️⃣ Google Drive Setup (5 minutes)

### Step 2.1: Create Folder Structure

1. Go to: https://drive.google.com
2. Create main folder: `Attendance System`
3. Inside it, create event folders:
   - `Event A`
   - `Event B`
   - `Event C`

**Structure:**
```
📁 Attendance System
   ├── 📁 Event A
   ├── 📁 Event B
   └── 📁 Event C
```

### Step 2.2: Upload Participant Photos

1. Open `Event A` folder (for current event)
2. Upload all participant photos
3. Name photos clearly: `john_doe.jpg`, `jane_smith.jpg`

**Photo Requirements:**
- ✅ Clear face visible
- ✅ Good lighting
- ✅ One person per photo
- ✅ Formats: .jpg, .jpeg, .png
- ✅ Filename = Person's name

### Step 2.3: Share Folder with Service Account

1. Open the **event folder** (e.g., `Event A`)
2. Click **"Share"** button
3. Paste the service account email
4. Set permission to **"Editor"**
5. **UNCHECK** "Notify people"
6. Click **"Share"**

### Step 2.4: Get Folder ID

1. Open the event folder
2. Look at the URL:
   ```
   https://drive.google.com/drive/folders/1a2b3c4d5e6f7g8h9i0j
                                           ^^^^^^^^^^^^^^^^^^^
                                           This is the folder ID
   ```
3. **Copy the folder ID** - you'll need it for config.py

---

## 3️⃣ Google Sheets Setup (3 minutes)

### Step 3.1: Create Spreadsheet

1. Go to: https://sheets.google.com/
2. Click **"+ Blank"**
3. Name it: `Event 2025 Attendance`

### Step 3.2: Set Up Headers

In the first row, add these headers:

| A       | B    | C    | D      | E      |
|---------|------|------|--------|--------|
| Name    | Date | Time | Action | Device |

### Step 3.3: Share with Service Account

1. Click **"Share"** button
2. Paste the service account email
3. Set permission to **"Editor"**
4. **UNCHECK** "Notify people"
5. Click **"Share"**

### Step 3.4: Get Sheet ID

Look at the URL:
```
https://docs.google.com/spreadsheets/d/1x2y3z4a5b6c7d8e9f0g/edit
                                        ^^^^^^^^^^^^^^^^^^^
                                        This is the sheet ID
```
**Copy the sheet ID** - you'll need it for config.py

---

## 4️⃣ Install Dependencies (2 minutes)

Open terminal/command prompt in your project folder:

```bash
# Install all required libraries
pip install opencv-python
pip install insightface
pip install onnxruntime
pip install pandas
pip install openpyxl
pip install gspread
pip install oauth2client
pip install google-api-python-client
pip install google-auth-httplib2
pip install google-auth-oauthlib
pip install playsound
```

Or install from requirements file:
```bash
pip install -r requirements.txt
```

---

## 5️⃣ Configure Your Event (5 minutes)

### Step 5.1: Open config.py

Find these sections and update:

```python
# ==================== EVENT CONFIGURATION ====================

EVENT_NAME = "Annual Conference October 2025"  # Change this

EVENT_DATES = ["2025-10-28", "2025-10-29", "2025-10-30"]  # Your event dates

DRIVE_FOLDER_ID = "PASTE_YOUR_DRIVE_FOLDER_ID_HERE"  # From Step 2.4

SHEET_ID = "PASTE_YOUR_SHEET_ID_HERE"  # From Step 3.4

# ==================== DEVICE CONFIGURATION ====================

DEVICE_NAME = "Device-A"  # Change for each device

ACTION_NAME = "Attendance"  # What this device records
```

### Step 5.2: Save config.py

That's it! Configuration complete for first device.

---

## 6️⃣ Setup Multiple Devices (Optional)

If you need multiple devices (e.g., one for Attendance, one for Lunch):

### Method 1: Create Device-Specific Configs

**For Device A (Attendance):**
1. Copy `config.py` to `config_device_a.py`
2. Set:
   ```python
   DEVICE_NAME = "Device-A"
   ACTION_NAME = "Attendance"
   ```

**For Device B (Lunch):**
1. Copy `config.py` to `config_device_b.py`
2. Set:
   ```python
   DEVICE_NAME = "Device-B"
   ACTION_NAME = "Lunch"
   ```

**Before running on each device:**
```bash
# On Device A:
cp config_device_a.py config.py
python main.py

# On Device B:
cp config_device_b.py config.py
python main.py
```

### Method 2: Edit config.py on Each Device

Simply edit `config.py` on each device to set different:
- `DEVICE_NAME`
- `ACTION_NAME`

---

## 7️⃣ Run the System (1 minute)

### Step 7.1: First Run

```bash
python main.py
```

### Step 7.2: What You'll See

```
============================================================
🌐 Connecting to Google Sheets...
============================================================
✅ Connected to Google Sheets successfully!
   📊 Sheet: Event 2025 Attendance
   📱 Device: Device-A
   🎯 Action: Attendance
============================================================

============================================================
📸 Syncing participant photos from Google Drive...
============================================================
✅ Connected to Google Drive
   📁 Folder: Event-2025-Oct
   🔍 Checking Drive folder for photos...
   📊 Found 15 photos in Drive
   📊 Found 0 photos locally

   📥 Downloading 15 new photos...
      • john_doe.jpg... ✅
      • jane_smith.jpg... ✅
      ...

   ✅ Successfully downloaded 15/15 photos

   📊 Total participants: 15
============================================================

Loading participant photos...
⚡ Loaded face data for 15 participants from cache
Total participants loaded: 15

Webcam started. Press 'q' to quit.
```

### Step 7.3: Test Recognition

1. Stand in front of webcam
2. Wait 2 seconds
3. Should see: "✅ Recognized: Your Name"
4. Check Google Sheet - new row should appear!

---

## 8️⃣ Troubleshooting

### ❌ "DRIVE_FOLDER_ID not set"
**Solution:** Edit `config.py` and paste your Drive folder ID

### ❌ "SHEET_ID not set"
**Solution:** Edit `config.py` and paste your Google Sheet ID

### ❌ "credentials.json not found"
**Solution:** 
1. Download credentials from Google Cloud Console
2. Rename to `credentials.json`
3. Put in same folder as `main.py`

### ❌ "Spreadsheet not found" or "Drive folder not found"
**Solution:** 
1. Make sure you shared with service account email
2. Check you used correct ID (not the full URL)
3. Service account needs "Editor" permission

### ❌ "No photos found in Drive folder"
**Solution:**
1. Check you uploaded photos to correct folder
2. Check photo format (.jpg, .jpeg, .png)
3. Check you're using the SUBFOLDER ID, not parent folder

### ❌ "No face detected"
**Solution:**
1. Check lighting (need good light on face)
2. Face camera directly
3. Make sure webcam is working
4. Try adjusting `match_threshold` in config.py

### ❌ "Could not download photos"
**Solution:**
1. Check internet connection
2. Check Google Drive API is enabled
3. Check service account has access to folder

### ⚠️ "Already recorded today"
**Solution:** This is normal! Same person can't record same action twice per day.

---

## 🎉 Success Checklist

Before your event, make sure:

- ✅ Google Cloud project created
- ✅ Google Sheets API enabled
- ✅ Google Drive API enabled
- ✅ Service account created
- ✅ credentials.json downloaded
- ✅ Drive folder created and shared
- ✅ Photos uploaded to Drive
- ✅ Google Sheet created and shared
- ✅ config.py updated with IDs
- ✅ All Python libraries installed
- ✅ Program runs successfully
- ✅ Face recognition working
- ✅ Data appears in Google Sheet
- ✅ Multiple devices configured (if needed)

---

## 📞 Quick Reference

**Important Files:**
- `config.py` - Main configuration
- `credentials.json` - Google API credentials
- `participants_photo/` - Downloaded photos (auto-created)

**Important IDs to Keep:**
- Drive Folder ID: (your long ID here)
- Sheet ID: (your long ID here)
- Service Account Email: attendance-bot@...

**For Next Event:**
1. Create new Drive subfolder
2. Upload new photos
3. Create new Google Sheet
4. Update config.py with new IDs
5. Done!

---

## 🆘 Need Help?

Check these in order:
1. Read error message carefully
2. Check troubleshooting section above
3. Verify all setup steps completed
4. Check config.py settings
5. Test internet connection
6. Restart the program

Good luck with your event! 🎊