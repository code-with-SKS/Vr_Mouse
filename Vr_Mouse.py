import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math


CAM_WIDTH = 640
CAM_HEIGHT = 480


SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()


smoothening = 7
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0


mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.75,
    min_tracking_confidence=0.75
)

cap = cv2.VideoCapture(0)
cap.set(3, CAM_WIDTH)
cap.set(4, CAM_HEIGHT)

def distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)

    h, w, _ = frame.shape

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            lm_list = []

            for id, lm in enumerate(hand_landmarks.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append((cx, cy))

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            if lm_list:
                index_finger = lm_list[8]
                thumb = lm_list[4]

                x, y = index_finger

                
                screen_x = np.interp(x, [100, CAM_WIDTH - 100], [0, SCREEN_WIDTH])
                screen_y = np.interp(y, [100, CAM_HEIGHT - 100], [0, SCREEN_HEIGHT])

               
                curr_x = prev_x + (screen_x - prev_x) / smoothening
                curr_y = prev_y + (screen_y - prev_y) / smoothening

                pyautogui.moveTo(curr_x, curr_y)

                prev_x, prev_y = curr_x, curr_y

              
                cv2.circle(frame, index_finger, 10, (255, 0, 255), cv2.FILLED)

                
                dist = distance(index_finger, thumb)

                if dist < 35:
                    cv2.circle(frame, index_finger, 15, (0, 255, 0), cv2.FILLED)
                    pyautogui.click()
                    cv2.putText(
                        frame,
                        "Click",
                        (20, 70),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        3
                    )

    cv2.putText(
        frame,
        "Virtual Mouse - Press Q to Quit",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    cv2.imshow("VR Mouse using OpenCV", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
