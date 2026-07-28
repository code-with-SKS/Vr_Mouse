import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time

CAM_WIDTH = 640
CAM_HEIGHT = 480

SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

smoothening = 7
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0

click_delay = 0.5
last_action_time = 0

screenshot_count = 1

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

    results = hands.process(rgb_frame)

    h, w, _ = frame.shape

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            lm_list = []

            for lm in hand_landmarks.landmark:
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append((cx, cy))

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            if len(lm_list) >= 21:

                thumb = lm_list[4]
                index_finger = lm_list[8]
                middle_finger = lm_list[12]
                ring_finger = lm_list[16]

                
                x, y = index_finger

                screen_x = np.interp(
                    x,
                    [100, CAM_WIDTH - 100],
                    [0, SCREEN_WIDTH]
                )

                screen_y = np.interp(
                    y,
                    [100, CAM_HEIGHT - 100],
                    [0, SCREEN_HEIGHT]
                )

                curr_x = prev_x + (screen_x - prev_x) / smoothening
                curr_y = prev_y + (screen_y - prev_y) / smoothening

                pyautogui.moveTo(curr_x, curr_y)

                prev_x, prev_y = curr_x, curr_y

                cv2.circle(
                    frame,
                    index_finger,
                    10,
                    (255, 0, 255),
                    cv2.FILLED
                )
    
                dist_index = distance(thumb, index_finger)
                dist_middle = distance(thumb, middle_finger)
                dist_ring = distance(thumb, ring_finger)

                current_time = time.time()
                
                if (
                    dist_index < 35 and
                    current_time - last_action_time > click_delay
                ):
                    pyautogui.click(button="left")
                    last_action_time = current_time

                    cv2.putText(
                        frame,
                        "LEFT CLICK",
                        (20, 70),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        3
                    )

                elif (
                    dist_middle < 35 and
                    current_time - last_action_time > click_delay
                ):
                    pyautogui.click(button="right")
                    last_action_time = current_time

                    cv2.putText(
                        frame,
                        "RIGHT CLICK",
                        (20, 70),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (255, 0, 0),
                        3
                    )
      
                elif (
                    dist_ring < 35 and
                    current_time - last_action_time > 1
                ):
                    screenshot = pyautogui.screenshot()

                    filename = f"screenshot_{screenshot_count}.png"
                    screenshot.save(filename)

                    screenshot_count += 1
                    last_action_time = current_time

                    cv2.putText(
                        frame,
                        "SCREENSHOT SAVED",
                        (20, 70),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 0, 255),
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

    cv2.imshow("Virtual Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
