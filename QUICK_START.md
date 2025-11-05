# ⚡ Quick Start Guide - For Event Staff

This guide is for setting up additional devices for your event.

---

## 📦 What You'll Receive

A USB drive or download link with:
```
attendance-system/
├── credentials.json          (Don't modify!)
├── config_device_a.py       (Attendance device)
├── config_device_b.py       (Lunch device)
├── config_device_c.py       (Registration device)
├── main.py                  (Main program)
├── All other Python files...
└── README.txt               (This file)
```

---

## 🚀 Setup Steps (5 minutes)

### Step 1: Install Python (if not installed)

**Windows:**
1. Download: https://www.python.org/downloads/
2. Run installer
3. ✅ **CHECK "Add Python to PATH"**
4. Click "Install Now"

**Mac:**
```bash
# Already installed, or use:
brew install python
```

### Step 2: Copy Files to Computer

1. Copy entire folder to Desktop or Documents
2. Remember the location!

### Step 3: Install Dependencies

Open Terminal (Mac) or Command Prompt (Windows) in the folder:

**Windows:**
```cmd
cd Desktop\attendance-system
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
cd ~/Desktop/attendance-system
pip3 install -r requirements.txt
```

Wait 2-3 minutes for installation to complete.

### Step 4: Choose Your Device Config

Based on what this device will record:

**For Attendance Device:**
```bash
cp config_device_a.py config.py
```

**For Lunch Device:**
```bash
cp config_device_b.py config.py
```

**For Registration Device:**
```bash
cp config_device_c.py config.py
```

### Step 5: Run the Program

```bash
python main.py
```

Or on Mac:
```bash
python3 main.py
```

---

## ✅ What You Should See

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
   
   📥 Downloading 15 new photos...
   
   ✅ Successfully downloaded 15/15 photos
   📊 Total participants: 15
============================================================

Webcam started. Press 'q' to quit.
```

**Webcam window will open** - you're ready!

---

## 🎯 Using the System

1. **Participant stands in front of camera**
2. **Wait 2 seconds**
3. **System recognizes face automatically**
4. **Shows:** "✅ Welcome, John Doe!"
5. **Saves to Google Sheet instantly**

### Duplicate Prevention

If someone tries to record twice:
- Shows: "🔵 John Doe already recorded Attendance today"
- Won't create duplicate entry
- They can record different actions (Attendance + Lunch OK)

---

## ⚠️ Troubleshooting

### "credentials.json not found"
**Fix:** Make sure you copied the entire folder, including `credentials.json`

### "No camera detected"
**Fix:**
1. Check webcam is plugged in
2. Close other apps using camera (Zoom, Skype, etc.)
3. Try unplugging and replugging webcam

### "No face detected"
**Fix:**
1. Stand closer to camera
2. Face camera directly
3. Check room lighting (need good light on face)
4. Remove glasses if reflection is an issue

### "Already recorded today"
**Fix:** This is normal! Person already recorded this action today.

### Photos not downloading
**Fix:**
1. Check internet connection
2. Close and restart program
3. Contact event organizer

---

## 📝 Daily Checklist

### Before Event Starts:
- ✅ Computer plugged in
- ✅ Webcam connected
- ✅ Internet connection working
- ✅ Program running
- ✅ Test with your own face
- ✅ Check Google Sheet showing data

### During Event:
- Monitor the screen
- If person not recognized, ask them to:
  - Remove glasses
  - Face camera directly
  - Stand still for 2 seconds

### After Event:
- Press 'Q' to quit
- Check Google Sheet for complete data
- Note any issues for organizer

---

## 🆘 Emergency Contacts

**Event Organizer:** [Your contact info]
**Technical Support:** [Your contact info]

---

## 💡 Tips

### Good Recognition:
✅ Good lighting
✅ Face camera directly
✅ Stand still
✅ Remove sunglasses
✅ About 1-2 meters from camera

### Poor Recognition:
❌ Dark room
❌ Side profile
❌ Moving while scanning
❌ Hat covering face
❌ Too close/far from camera

---

## 📊 Viewing Results

**Real-time:** Open this link on any device
[Google Sheet Link Here]

All devices update the same sheet in real-time!

---

## 🎉 You're Ready!

Questions? Contact the event organizer.

Good luck! 🚀