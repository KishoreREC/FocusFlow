import cv2
import mediapipe as mp
import time
import pyautogui
import threading
from playsound import playsound
import screen_brightness_control as sbc

# Initialize Mediapipe Face Mesh
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)
mp_draw = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)

# Time tracking
away_start = None
AWAY_THRESHOLD = 3  # seconds

def play_alarm():
    playsound("alert.mp3")

def eyes_forward(landmarks):
    # Eye landmark indices
    left_eye = [33, 133]
    right_eye = [362, 263]
    
    # Eye width calculation
    left_eye_width = abs(landmarks[left_eye[0]].x - landmarks[left_eye[1]].x)
    right_eye_width = abs(landmarks[right_eye[0]].x - landmarks[right_eye[1]].x)
    
    return left_eye_width > 0.02 and right_eye_width > 0.02

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)
    
    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            mp_draw.draw_landmarks(frame, face_landmarks, mp_face_mesh.FACEMESH_CONTOURS)
            
            if eyes_forward(face_landmarks.landmark):
                away_start = None  # reset
            else:
                if away_start is None:
                    away_start = time.time()
                elif time.time() - away_start > AWAY_THRESHOLD:
                    print("⚠ Eyes away detected!")
                    
                    
                    threading.Thread(target=play_alarm, daemon=True).start()
                    
                   
                    pyautogui.alert("Stay Focused! You're looking away.")
                    
                    
                    sbc.set_brightness(30)
                    time.sleep(1)
                    sbc.set_brightness(100)
                    
                    away_start = time.time()
    
    cv2.imshow("FocusFlow", frame)
    
    if cv2.waitKey(1) & 0xFF == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()
