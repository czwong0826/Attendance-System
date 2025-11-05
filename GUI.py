import cv2
import numpy as np
import pandas as pd
from datetime import datetime
import attendance 
import os
from config import records_folder

# Colors (BGR format)
COLOR_GREEN = (0, 255, 0)
COLOR_RED = (0, 0, 255)
COLOR_BLUE = (255, 150, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_GRAY = (200, 200, 200)

# Global variables to track recognition status
last_recognized_name = None
last_recognition_time = None
recognition_message = "Ready to scan..."
message_color = COLOR_WHITE


def draw_header(frame, total_participants):
    """Draw header bar with system info"""
    h, w = frame.shape[:2]
    
    # Dark header bar
    cv2.rectangle(frame, (0, 0), (w, 60), (50, 50, 50), -1)
    
    # System title
    cv2.putText(frame, "Face Recognition Attendance System", 
                (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_WHITE, 2, cv2.LINE_AA)
    
    # Current time
    current_time = datetime.now().strftime("%H:%M:%S")
    cv2.putText(frame, current_time, 
                (w - 150, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.55, COLOR_GRAY, 2, cv2.LINE_AA)
    
    # Participant count
    cv2.putText(frame, f"Participants: {total_participants}", 
                (20, 55), cv2.FONT_HERSHEY_SIMPLEX, 0.35, COLOR_GRAY, 1, cv2.LINE_AA)
    
    # Today's sign-ins count
    today = datetime.now().strftime("%Y-%m-%d")
    try:
        records = pd.read_excel(os.path.join(records_folder, f"{today}.xlsx"))
        today_count = len(records[records["Date"] == today])
        cv2.putText(frame, f"Today's Sign-ins: {today_count}", 
                (w - 280, 55), cv2.FONT_HERSHEY_SIMPLEX, 0.35, COLOR_GRAY, 1, cv2.LINE_AA)
    except:
        pass
    
    return frame


def draw_footer(frame):
    """Draw footer bar with instructions"""
    h, w = frame.shape[:2]
    
    # Dark footer bar
    cv2.rectangle(frame, (0, h - 40), (w, h), (50, 50, 50), -1)
    
    # Instructions
    cv2.putText(frame, "Press 'Q' to quit", 
                (20, h - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.35, COLOR_GRAY, 1, cv2.LINE_AA)
    
    return frame


def draw_status_box(frame):
    """Draw status box showing recognition result"""
    global recognition_message, message_color
    
    h, w = frame.shape[:2]
    
    # Status box settings
    box_height = 50  # Reduced from 80
    box_y = h - 100  # Position near bottom (100 pixels from bottom)
    
    # Status box background
    cv2.rectangle(frame, (20, box_y), (w - 20, box_y + box_height), 
                  (40, 40, 40), -1)
    cv2.rectangle(frame, (20, box_y), (w - 20, box_y + box_height), 
                  message_color, 2)
    
    # Calculate text width to center it
    text_size = cv2.getTextSize(recognition_message, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0]
    text_x = (w - text_size[0]) // 2  # Center horizontally
    text_y = box_y + 33
    
    # Status message (smaller font)
    cv2.putText(frame, recognition_message, 
                (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 0.6,  # Reduced from 0.9
                message_color, 2, cv2.LINE_AA)
    
    return frame


def draw_face_box(frame, face_detected=False):
    """Draw guide box for face positioning"""
    h, w = frame.shape[:2]
    
    # Center box for face alignment
    box_w = 300
    box_h = 400
    x1 = (w - box_w) // 2
    y1 = (h - box_h) // 2
    x2 = x1 + box_w
    y2 = y1 + box_h
    
    # Color changes based on detection
    color = COLOR_GREEN if face_detected else COLOR_BLUE
    
    # Draw corner brackets (looks modern)
    corner_length = 30
    thickness = 3
    
    # Top-left
    cv2.line(frame, (x1, y1), (x1 + corner_length, y1), color, thickness)
    cv2.line(frame, (x1, y1), (x1, y1 + corner_length), color, thickness)
    
    # Top-right
    cv2.line(frame, (x2, y1), (x2 - corner_length, y1), color, thickness)
    cv2.line(frame, (x2, y1), (x2, y1 + corner_length), color, thickness)
    
    # Bottom-left
    cv2.line(frame, (x1, y2), (x1 + corner_length, y2), color, thickness)
    cv2.line(frame, (x1, y2), (x1, y2 - corner_length), color, thickness)
    
    # Bottom-right
    cv2.line(frame, (x2, y2), (x2 - corner_length, y2), color, thickness)
    cv2.line(frame, (x2, y2), (x2, y2 - corner_length), color, thickness)
    
    # Instruction text
    if not face_detected:
        cv2.putText(frame, "Position your face here", 
                    (x1 + 30, y2 + 30), cv2.FONT_HERSHEY_SIMPLEX, 
                    0.6, color, 2)
    
    return frame


def update_recognition_status(name=None, success=True, similarity=0.0, already_signed=False):
    """Update the recognition status message"""
    global recognition_message, message_color, last_recognized_name, last_recognition_time
    
    if success and name:
        if not already_signed:
            recognition_message = f"Welcome, {name}!"
            message_color = COLOR_GREEN

        else:
            recognition_message = f"{name} have already signed today"
            message_color = COLOR_GREEN
            
        last_recognized_name = name
        last_recognition_time = datetime.now()
    
    elif not success:
        recognition_message = f"Face not recognized (Score: {similarity:.0%})"
        message_color = COLOR_RED
    else:
        recognition_message = "Scanning for faces..."
        message_color = COLOR_BLUE


def enhance_frame(frame, total_participants=0, face_detected=False):
# Apply all UI enhancements to frame
    # Draw all UI elements
    frame = draw_header(frame, total_participants)
    frame = draw_status_box(frame)
    #frame = draw_face_box(frame, face_detected)
    frame = draw_footer(frame)
    
    return frame