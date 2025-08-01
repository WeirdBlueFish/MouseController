import cv2
import mediapipe as mp
import pyautogui
import math


pyautogui.FAILSAFE = False

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

screen_width, screen_height = pyautogui.size()

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("Ignoring empty camera frame.")
        continue

    
    image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
    
    
    results = hands.process(image)
    
    
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

   
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
           
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            
            index_finger_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            
            thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]

            
            h, w, _ = image.shape
            index_x, index_y = int(index_finger_tip.x * w), int(index_finger_tip.y * h)
            thumb_x, thumb_y = int(thumb_tip.x * w), int(thumb_tip.y * h)

           
           
            screen_x = (index_x / w) * screen_width
            screen_y = (index_y / h) * screen_height
            
           
            pyautogui.moveTo(screen_x, screen_y)
            
           
            distance = math.sqrt((thumb_x - index_x)**2 + (thumb_y - index_y)**2)
            
            
            if distance < 40:
                
                cv2.circle(image, (thumb_x, thumb_y), 15, (0, 255, 0), cv2.FILLED)
                pyautogui.click()

  
    cv2.imshow('Virtual Mouse - Press Q to Quit', image)
    

    if cv2.waitKey(5) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()