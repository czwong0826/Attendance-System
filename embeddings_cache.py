import pickle
import os
from config import participants_folder, supported_formats

# File to save processed face data
CACHE_FILE = "face_data_cache.pkl"


def save_embeddings(all_faces):
    with open(CACHE_FILE, 'wb') as f:
        pickle.dump(all_faces, f)
    print(f"💾\033[33m Saved face data for {len(all_faces)} participants \033[0m", flush=True)


def load_embeddings():
    """Load previously saved face data"""
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, 'rb') as f:
            all_faces = pickle.load(f)
        print(f"⚡\033[33m Loaded face data for {len(all_faces)} participants from cache\033[0m", flush=True)
        return all_faces
    return None


def get_cache_status():
    """Check cache status and return what needs to be done"""
    # If no cache file exists, need full rebuild
    if not os.path.exists(CACHE_FILE):
        print("\033[33m🔍 No cache found - will process all photos\033[0m", flush=True)
        return "full_rebuild", None, None, None
    
    # Load cached data
    try:
        cached_faces = load_embeddings()
        if cached_faces is None:
            print("\033[33m🔍 Cache file corrupted - will process all photos\033[0m", flush=True)
            return "full_rebuild", None, None, None
    except:
        print("\033[33m🔍 Cache file unreadable - will process all photos\033[0m", flush=True)
        return "full_rebuild", None, None, None
    
    # Get current photo files in folder
    current_photos = set()
    for filename in os.listdir(participants_folder):
        if filename.lower().endswith((supported_formats)):
            current_photos.add(filename)
    
    # Get photos that were cached
    cached_photos = set(cached_faces.keys())
    
    # Check for deleted photos
    deleted_photos = cached_photos - current_photos
    if deleted_photos:
        print(f"\033[33m🔍 Detected deleted photos: {deleted_photos}\033[0m", flush=True)
        return "full_rebuild", None, None, None
    
    # Check for new photos
    new_photos = current_photos - cached_photos
    if new_photos:
        print(f"\033[33m🔍 Detected new photos: {new_photos}\033[0m", flush=True)
        return "incremental", cached_faces, new_photos, None
    
    # No changes - cache is good
    return "use_cache", cached_faces, None, None