import cv2
import mediapipe as mp

# Initialize MediaPipe Hands and Face Detection
mp_hands = mp.solutions.hands
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# Setup models
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

face_detection = mp_face_detection.FaceDetection(
    model_selection=0, # 0 for short-range faces (within 2 meters)
    min_detection_confidence=0.5
)

cap = cv2.VideoCapture(0)

print("Running Face + Hand tracking. Press 'q' inside the video window to close.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        continue

    # Flip the image for a natural mirror view
    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape
    
    # Convert BGR to RGB
    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process both models
    hand_results = hands.process(image_rgb)
    face_results = face_detection.process(image_rgb)

    # 1. TRACK AND DRAW HANDS
    if hand_results.multi_hand_landmarks:
        for hand_landmarks in hand_results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=4), # Joints
                mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=2)  # Skeleton Lines
            )

    # 2. TRACK AND DRAW FACE BOX (The box highlighted in your image)
    if face_results.detections:
        for face_idx, detection in enumerate(face_results.detections):
            # Extract face bounding box dimensions from MediaPipe
            bboxC = detection.location_data.relative_bounding_box
            xmin = int(bboxC.xmin * w)
            ymin = int(bboxC.ymin * h)
            box_width = int(bboxC.width * w)
            box_height = int(bboxC.height * h)
            
            # Draw the green tracking rectangle over the face
            cv2.rectangle(frame, (xmin, ymin), (xmin + box_width, ymin + box_height), (0, 255, 0), 2)
            
            # Put the big yellow tracking number "2" right in the middle of the box
            text_x = xmin + int(box_width / 2) - 15
            text_y = ymin + int(box_height / 2) + 15
            cv2.putText(
                frame, "2", (text_x, text_y), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 255), 4
            )
            
            # Put the resolution tag text above the box (e.g., "MIND 347x189")
            label_text = f"MIND {box_width}x{box_height}"
            cv2.putText(
                frame, label_text, (xmin, ymin - 10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2
            )

    # Display window
    cv2.imshow('Face and Hand Tracking', frame)

    # Safe closing check
    key = cv2.waitKey(1) & 0xFF
    window_closed = cv2.getWindowProperty('Face and Hand Tracking', cv2.WND_PROP_VISIBLE) < 1
    if key == ord('q') or window_closed:
        break

cap.release()
cv2.destroyAllWindows()
