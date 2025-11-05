import cv2
import numpy as np
from insightface.app import FaceAnalysis
import os
from config import *

# Setup face detection (this is from InsightFace library)
face_app = FaceAnalysis(providers=['CPUExecutionProvider'])
face_app.prepare(ctx_id=0, det_size=(640, 640))


#fix bad lighting so faces are easier to recognize
def improve_lighting(image):     
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    
    # Convert to LAB color space (learned this improves face recognition)
    lab_image = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    lab_image[:,:,0] = clahe.apply(lab_image[:,:,0])
    
    # Convert back to normal colors
    result = cv2.cvtColor(lab_image, cv2.COLOR_LAB2BGR)
    return result


#Rotate the face makes matching more accurate
def fix_face_angle(image):

    # Try to detect face first
    faces = face_app.get(image)
    if len(faces) == 0:
        return image  # no face found, return original
    
    face = faces[0]
    
    # Check if we have eye positions
    if hasattr(face, 'kps') and face.kps is not None:
        left_eye = face.kps[0]
        right_eye = face.kps[1]
        
        # Calculate the angle between eyes
        eye_y_diff = right_eye[1] - left_eye[1]
        eye_x_diff = right_eye[0] - left_eye[0]
        angle = np.degrees(np.arctan2(eye_y_diff, eye_x_diff))
        
        # Find center point between eyes
        center_x = (left_eye[0] + right_eye[0]) / 2
        center_y = (left_eye[1] + right_eye[1]) / 2
        center = (center_x, center_y)
        
        # Rotate the image to make eyes horizontal
        rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(image, rotation_matrix, 
                                 (image.shape[1], image.shape[0]),
                                 flags=cv2.INTER_CUBIC)
        return rotated
    
    return image


def get_face_data(image):
    """Get face information from an image (optimized for speed)"""
    # Apply preprocessing (this is still important for accuracy)
    straight_face = fix_face_angle(image)
    better_lighting = improve_lighting(straight_face)
    
    # Get single embedding (much faster than augmentation)
    faces = face_app.get(better_lighting)
    if faces:
        return faces[0].normed_embedding
    
    return None


def load_all_participants():
    """Load all participant photos and get their face data"""
    saved_faces = {}
    
    # Go through each file in the participants folder
    for filename in os.listdir(participants_folder):
        # Skip if not an image file
        if not filename.lower().endswith(supported_formats):
            continue
        
        # Read the image
        file_path = os.path.join(participants_folder, filename)
        photo = cv2.imread(file_path)
        if photo is None:
            continue

        # Get face data from the photo
        face_data = get_face_data(photo)
        if face_data is None:
            print(f"⚠️ No face found in {filename}", flush=True)
            continue

        # Save it with the filename
        saved_faces[filename] = face_data
        print(f"✅ Loaded {filename}", flush=True)
    
    return saved_faces


def load_specific_participants(photo_list):
    """Load only specific photos (for incremental updates)"""
    saved_faces = {}
    
    for filename in photo_list:
        # Read the image
        file_path = os.path.join(participants_folder, filename)
        photo = cv2.imread(file_path)
        if photo is None:
            print(f"⚠️ Could not read {filename}", flush=True)
            continue

        # Get face data from the photo
        face_data = get_face_data(photo)
        if face_data is None:
            print(f"⚠️ No face found in {filename}", flush=True)
            continue

        # Save it with the filename
        saved_faces[filename] = face_data
        print(f"✅ Loaded {filename}", flush=True)
    
    return saved_faces


def get_webcam_face_data(frame_bytes):
    """Get face data from webcam frame"""
    # Convert bytes back to image
    img_array = np.frombuffer(frame_bytes, np.uint8)
    frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    # Fix angle and improve lighting
    frame = fix_face_angle(frame)
    frame = improve_lighting(frame)
    
    # Get face data
    faces = face_app.get(frame)
    if len(faces) == 0:
        return None

    return faces[0].normed_embedding


def find_matching_person(webcam_face_data, all_participant_faces):
    """Compare webcam face with all saved faces to find a match"""
    highest_score = 0
    matched_person = None

    # Check similarity with each saved face
    for filename, saved_face_data in all_participant_faces.items():
        # Calculate how similar they are
        score = np.dot(saved_face_data, webcam_face_data) / (
            np.linalg.norm(saved_face_data) * np.linalg.norm(webcam_face_data)
        )
        
        # Keep track of best match
        if score > highest_score:
            highest_score = score
            matched_person = os.path.splitext(filename)[0]  # remove file extension

    # Check if score is good enough
    if highest_score >= match_threshold:
        return matched_person, highest_score
    
    return None, highest_score