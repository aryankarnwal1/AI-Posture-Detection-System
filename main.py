import numpy as np
import threading
import pyttsx3
import time
import cv2
import mediapipe as mp

def speak_alert(message):

    temp_engine = pyttsx3.init()

    voices = temp_engine.getProperty('voices')

    # Female voice
    temp_engine.setProperty('voice', voices[1].id)

    temp_engine.setProperty('rate', 165)

    temp_engine.say(message)

    temp_engine.runAndWait()

#initialize mediapipe
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

#voice engine
engine = pyttsx3.init()

#alert cooldown
last_alert_time = 0

#drawing utility
mp_draw = mp.solutions.drawing_utils

#open webcam
cap = cv2.VideoCapture(0)

def calculate_angle(a,b,c):
        
        a = np.array(a)
        b = np.array(b)
        c = np.array(c)

        radian = np.arctan2(
            c[1] - b[1],
            c[0] - b[0]
        ) - np.arctan2(
            a[1] - b[1],
            a[0] - b[0]
        )

        angle = np.abs(radian * 180.0/ np.pi)

        if angle> 180:
            angle = 360 -angle

        return angle

while True:
    success, frame = cap.read()

    if not success:
        break


    #flip frame for mirror effects
    frame = cv2.flip(frame,1)

    #covert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    #process frame
    results = pose.process(rgb_frame)

    posture_text = "No Person Detected"

    #draw landmarks
    if results.pose_landmarks:

        mp_draw.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        #get landmarks
        landmarks = results.pose_landmarks.landmark

        #nose
        nose = landmarks[mp_pose.PoseLandmark.NOSE]

        #shoulders
        left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER]
        right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER]

        # Ear
        left_ear = landmarks[mp_pose.PoseLandmark.LEFT_EAR]

        # Hip
        left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP]

        #shoulder center
        shoulder_x = (left_shoulder.x + right_shoulder.x)/2

        #calculate neck angle
        neck_angle = calculate_angle(
            [left_ear.x, left_ear.y],
            [left_shoulder.x, left_shoulder.y],
            [left_hip.x, left_hip.y]
        )

        #check posture
        if neck_angle < 145:
            posture_text = "Bad Posture"
            color = (0,0,255) #Red

            #current time
            current_time = time.time()

            
            if current_time - last_alert_time >= 5:
                threading.Thread(
                    target=speak_alert,
                    args=("Fix your Posture",)
                ).start()
                last_alert_time = current_time
        else:
            posture_text = "Good Posture"
            color = (0, 255, 0) #Green


        #show psoture texts
        cv2.putText(
            frame,
            posture_text,
            (50,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            color,
            2
        )

        cv2.putText(
            frame,
            f"Neck Angle: {int(neck_angle)}",
            (50,100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255,255,255),
            2
        )

        #show window
        cv2.imshow("AI Posture Detection", frame)

        #press q to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
