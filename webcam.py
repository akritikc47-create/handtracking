import cv2
import mediapipe as mp

# 1. Initialize MediaPipe Hands Setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# 2. Open Laptop Webcam Feed
cap = cv2.VideoCapture(0)

# Set resolution sizes
WIDTH, HEIGHT = 640, 480
cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)

print("System running... Press 'q' inside the video window to close.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Flip horizontally for natural mirror look
    frame = cv2.flip(frame, 1)
    
    # MediaPipe requires RGB format, OpenCV captures in BGR
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # 3. If a hand is found, calculate the boundary box coordinates
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            
            # Lists to store all X and Y points to find the boundary borders
            x_list = []
            y_list = []
            
            for lm in hand_landmarks.landmark:
                # Convert normalized landmarks back to pixel coordinates
                cx, cy = int(lm.x * WIDTH), int(lm.y * HEIGHT)
                x_list.append(cx)
                y_list.append(cy)

            # Get the corners of our hand bounds box
            xmin, xmax = min(x_list), max(x_list)
            ymin, ymax = min(y_list), max(y_list)

            # Add padding so the green box isn't suffocating your hand
            padding = 25
            x1 = max(0, xmin - padding)
            y1 = max(0, ymin - padding)
            x2 = min(WIDTH, xmax + padding)
            y2 = min(HEIGHT, ymax + padding)

            # 4. Draw the Green Square (BGR Color: 0, 255, 0 | Thickness: 2)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # 5. Draw Text (Displays "HAND" and the box width x height like the trend video)
            box_width = x2 - x1
            box_height = y2 - y1
            info_text = f"HAND {box_width}x{box_height}"
            
            # Draw text just above the box border
            cv2.putText(frame, info_text, (x1, y1 - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            # Optional: Draw the skeletal connection lines over the fingers
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                                   mp_draw.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2), # Red joints
                                   mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2)) # Green paths

    # Display the final frame window
    cv2.imshow("Hand Tracking Overlay Trend", frame)

    # Press 'q' key on your keyboard to close out cleanly
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up system memory
cap.release()
cv2.destroyAllWindows()
