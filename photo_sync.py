"""
Auto-sync participant photos from Google Drive
All devices download photos from a shared Drive folder
No "master" device needed - manage photos directly in Google Drive
"""

import os
import io
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from googleapiclient.errors import HttpError
from config import CREDENTIALS_FILE, participants_folder, supported_formats, DRIVE_FOLDER_ID

drive_service = None


def connect_to_drive():
    """Connect to Google Drive API"""
    global drive_service
    
    try:
        # Check if credentials file exists
        if not os.path.exists(CREDENTIALS_FILE):
            print(f"❌ Error: {CREDENTIALS_FILE} not found!")
            print("   Please download it from Google Cloud Console")
            return False
        
        # Load credentials
        SCOPES = ['https://www.googleapis.com/auth/drive.readonly']  # Read-only access
        creds = service_account.Credentials.from_service_account_file(
            CREDENTIALS_FILE, scopes=SCOPES)
        
        drive_service = build('drive', 'v3', credentials=creds)
        
        # Test connection by trying to access the folder
        try:
            folder = drive_service.files().get(fileId=DRIVE_FOLDER_ID, fields='name').execute()
            print(f"✅ \033[32mConnected to Google Drive\033[0m")
            print(f"   📁 Folder: {folder.get('name', 'Unknown')}")
            return True
        except HttpError as e:
            if e.resp.status == 404:
                print("❌ Error: Drive folder not found!")
                print("   Make sure you:")
                print("   1. Shared the folder with the service account email")
                print("   2. Used the correct DRIVE_FOLDER_ID in config.py")
            else:
                print(f"❌ Error accessing Drive folder: {e}")
            return False
        
    except Exception as e:
        print(f"❌ Could not connect to Google Drive: {e}")
        return False


def get_drive_photos_list():
    """Get list of all photos in the Drive folder"""
    
    if drive_service is None:
        return []
    
    try:
        # Query for image files in the folder
        query = f"'{DRIVE_FOLDER_ID}' in parents and trashed=false"
        results = drive_service.files().list(
            q=query,
            fields="files(id, name, modifiedTime, size)",
            pageSize=1000  # Max results per request
        ).execute()
        
        files = results.get('files', [])
        
        # Filter only image files
        photo_files = [f for f in files if f['name'].lower().endswith(supported_formats)]
        
        return photo_files
        
    except Exception as e:
        print(f"⚠️ Could not list Drive photos: {e}")
        return []


def download_photo(file_id, filename):
    """Download a single photo from Drive"""
    
    if drive_service is None:
        return False
    
    try:
        local_path = os.path.join(participants_folder, filename)
        
        # Download the file
        request = drive_service.files().get_media(fileId=file_id)
        fh = io.BytesIO()
        downloader = MediaIoBaseDownload(fh, request)
        
        done = False
        while not done:
            status, done = downloader.next_chunk()
        
        # Save to local folder
        with open(local_path, 'wb') as f:
            f.write(fh.getvalue())
        
        return True
        
    except Exception as e:
        print(f"   ⚠️ Could not download {filename}: {e}")
        return False


def get_local_photos():
    """Get list of photos in local folder"""
    
    if not os.path.exists(participants_folder):
        os.makedirs(participants_folder)
        return {}
    
    local_photos = {}
    for filename in os.listdir(participants_folder):
        if filename.lower().endswith(supported_formats):
            file_path = os.path.join(participants_folder, filename)
            # Store filename and file size
            local_photos[filename] = os.path.getsize(file_path)
    
    return local_photos


def sync_photos():
    """
    Main sync function - downloads photos from Google Drive
    
    How it works:
    1. Gets list of photos in Drive folder
    2. Gets list of photos in local folder
    3. Downloads any missing photos
    4. Reports what was downloaded
    """
    
    print("\n" + "="*60)
    print("📸 Syncing participant photos from Google Drive...")
    print("="*60)
    
    # Connect to Drive
    if not connect_to_drive():
        print("⚠️  Could not connect to Google Drive")
        print("   Will use existing local photos only")
        print("="*60 + "\n")
        return False
    
    # Get photos from Drive
    print("   🔍 Checking Drive folder for photos...")
    drive_photos = get_drive_photos_list()
    
    if not drive_photos:
        print("   ⚠️  No photos found in Drive folder")
        print("   Make sure you uploaded photos to the correct folder")
        print("="*60 + "\n")
        return False
    
    print(f"   📊 Found {len(drive_photos)} photos in Drive")
    
    # Get local photos
    local_photos = get_local_photos()
    print(f"   📊 Found {len(local_photos)} photos locally")
    
    # Find photos to download
    to_download = []
    for drive_photo in drive_photos:
        filename = drive_photo['name']
        
        # Check if we don't have this photo locally
        if filename not in local_photos:
            to_download.append(drive_photo)
    
    # Download missing photos
    if to_download:
        print(f"\n   📥 Downloading {len(to_download)} new photos...")
        downloaded = 0
        
        for photo in to_download:
            filename = photo['name']
            file_id = photo['id']
            
            print(f"      • {filename}...", end=" ")
            if download_photo(file_id, filename):
                print("✅")
                downloaded += 1
            else:
                print("❌")
        
        print(f"\n   ✅ Successfully downloaded {downloaded}/{len(to_download)} photos")
    else:
        print("   ✅ All photos are up to date!")
    
    # Final summary
    final_local = get_local_photos()
    print(f"\n   📊 Total participants: {len(final_local)}")
    print("="*60 + "\n")
    
    return True


def check_for_updates():
    """
    Quick check if there are new photos in Drive
    Returns: number of new photos available
    """
    
    if drive_service is None:
        if not connect_to_drive():
            return 0
    
    try:
        drive_photos = get_drive_photos_list()
        local_photos = get_local_photos()
        
        # Count new photos
        new_count = 0
        for drive_photo in drive_photos:
            if drive_photo['name'] not in local_photos:
                new_count += 1
        
        return new_count
        
    except Exception as e:
        print(f"⚠️ Could not check for updates: {e}")
        return 0


# Optional: Check for updates periodically
def auto_sync_loop(interval_minutes=30):
    """
    Automatically check for new photos every N minutes
    (Optional feature - not used by default)
    """
    import time
    
    while True:
        new_photos = check_for_updates()
        if new_photos > 0:
            print(f"\n🔔 {new_photos} new photos available in Drive!")
            print("   Restart the program to download them.")
        
        time.sleep(interval_minutes * 60)