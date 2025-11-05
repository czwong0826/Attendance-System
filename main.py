import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from threading import Thread
import cv2
import os
import time
from config import *
from face_recognition import load_all_participants, load_specific_participants, get_webcam_face_data, find_matching_person
from attendance import create_todays_file, save_attendance
from embeddings_cache import save_embeddings, get_cache_status
from GUI import enhance_frame, update_recognition_status
import google_sheets  
import photo_sync  

# Create folders if they don't exist
os.makedirs(participants_folder, exist_ok=True)
os.makedirs(records_folder, exist_ok=True)

# ==================== CONNECT TO GOOGLE SHEETS ====================
print("\n" + "="*60)
print("🌐 Connecting to Google Sheets...")
print("="*60)
google_sheets.connect_to_sheet()
print("="*60 + "\n")
# ==================================================================

# ==================== SYNC PHOTOS FROM GOOGLE DRIVE ====================
print("="*60)
print("📸 Syncing participant photos from Google Drive...")
print("="*60)
photo_sync.sync_photos()
print("="*60 + "\n")
# =======================================================================

# Load all participant faces at startup
print("Loading participant photos...")
start_time = time.time()

status, cached_data, new_photos, deleted_photos = get_cache_status()
if status == "use_cache":
    # Cache is good, use it directly
    all_faces = cached_data
    
elif status == "incremental":
    # Only load new photos and merge with cache
    print(f"📸 Processing {len(new_photos)} new photos only...")
    new_faces = load_specific_participants(new_photos)
    all_faces = {**cached_data, **new_faces}  # Merge old and new
    save_embeddings(all_faces)
    
else:  # full_rebuild
    # Load everything from scratch
    print("📸 Processing all photos...")
    all_faces = load_all_participants()
    save_embeddings(all_faces)

load_time = time.time() - start_time
print(f"\n⏱️ Loading took {load_time:.2f} seconds")
print(f"Total participants loaded: {len(all_faces)}\n")

# Create today's attendance file
todays_file = create_todays_file()
current_frame = None
frame_timestamp = 0
face_detected_flag = False  # Track if face is detected for UI
current_recognized_name = None  # Track currently recognized person
last_encode_time = 0
encode_interval = 0.1


def check_faces_continuously():
    """This function runs in background and keeps checking for faces"""
    global current_frame, face_detected_flag, current_recognized_name, frame_timestamp
    last_processed_time = 0
    
    while True:
        # Wait before checking again
        time.sleep(check_interval)
        # Skip if no frame available
        if current_frame is None or frame_timestamp == last_processed_time:
            continue
        last_processed_time = frame_timestamp

        # Get face data from current frame
        webcam_face = get_webcam_face_data(current_frame)
        if webcam_face is None:
            face_detected_flag = False
            current_recognized_name = None
            update_recognition_status(success=False, similarity=0.0)
            print("❌ No face detected")
            continue

        face_detected_flag = True
        
        # Try to find matching person
        person_name, similarity = find_matching_person(webcam_face, all_faces)
        
        if person_name:
            # Found a match!
            current_recognized_name = person_name
            is_duplicate = not save_attendance(person_name, todays_file)
            update_recognition_status(name=person_name, success=True, 
                                      similarity=similarity, already_signed=is_duplicate)
            print(f"✅ Recognized: {person_name} (similarity: {similarity:.2f})")
        else:
            # No match found
            current_recognized_name = None
            update_recognition_status(success=False, similarity=similarity)
            print(f"❌ No match (best score: {similarity:.2f})")


# Start the background checking thread
checker_thread = Thread(target=check_faces_continuously)
checker_thread.daemon = True  # stops when main program stops
checker_thread.start()

# Start webcam
webcam = cv2.VideoCapture(0)
webcam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)   # Lower resolution
webcam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
webcam.set(cv2.CAP_PROP_FPS, 30)
print("Webcam started. Press 'q' to quit.\n")

# Set window size
cv2.namedWindow("Face Recognition Attendance System", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Face Recognition Attendance System", 800, 600)


frame_count = 0 
# Main loop - show webcam and capture frames
while True:
    # Read frame from webcam
    success, frame = webcam.read()
    if not success:
        continue

    frame_count += 1
    if frame_count % 2 == 0:
        enhanced_frame = enhance_frame(frame, len(all_faces), face_detected_flag)
    else:
        enhanced_frame = frame  # Show raw frame

    # Apply UI enhancements (including face bounding box)
    enhanced_frame = enhance_frame(frame, len(all_faces), face_detected_flag)
    current_time_ms = time.time()
    if current_time_ms - last_encode_time >= encode_interval:
        current_frame = cv2.imencode(".png", frame)[1].tobytes()
        last_encode_time = current_time_ms

    # Save frame for the background thread to process
    frame_timestamp = time.time()
    
    # Show the webcam window
    cv2.imshow("Face Recognition Attendance System", enhanced_frame)
    manual_name = None
    # Check if user pressed 'q' to quit
    if cv2.waitKey(1) == ord("q"):
        break

# Cleanup
webcam.release()
cv2.destroyAllWindows()
print("\nProgram ended")





'''
 *                        _oo0oo_
 *                       o8888888o
 *                       88" . "88
 *                       (| -_- |)
 *                       0\  =  /0
 *                     ___/`---'\___
 *                   .' \\|     |// '.
 *                  / \\|||  :  |||// \
 *                 / _||||| -:- |||||- \
 *                |   | \\\  - /// |   |
 *                | \_|  ''\---/''  |_/ |
 *                \  .-\__  '-'  ___/-. /
 *              ___'. .'  /--.--\  `. .'___
 *           ."" '<  `.___\_<|>_/___.' >' "".
 *          | | :  `- \`.;`\ _ /`;.`/ - ` : | |
 *          \  \ `_.   \_ __\ /__ _/   .-` /  /
 *      =====`-.____`.___ \_____/___.-`___.-'=====
 *                        `=---='
 * 
 * 
 *      ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 * 
 *        Buddha bless | never crash | never bug
'''