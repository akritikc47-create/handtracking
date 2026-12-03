import cv2
import pygame
import random
import sys
import mediapipe as mp

# 1. Initialize Pygame Window
pygame.init()
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hand Tracking Particles")
clock = pygame.time.Clock()

# 2. Initialize MediaPipe Hand Tracking
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# 3. Initialize Webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)

# List to store particle data: [x, y, radius, vx, vy, alpha]
particles = []

running = True
while running:
    # FIX: Correctly call pygame.event.get() instead of pygame.get()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Read webcam frame
    ret, frame = cap.read()
    if not ret:
        break

    # Flip horizontally for natural mirror view & convert color to RGB
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process hand tracking
    results = hands.process(rgb_frame)
    
    finger_x, finger_y = None, None

    # If hands are found, find the index finger tip
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Landmark 8 is the INDEX_FINGER_TIP
            index_tip = hand_landmarks.landmark[8]
            finger_x = int(index_tip.x * WIDTH)
            finger_y = int(index_tip.y * HEIGHT)

    # 4. Particle Generation Logic
    if finger_x is not None and finger_y is not None:
        # Spawn 5 new particles every frame at the finger position
        for _ in range(5):
            particles.append([
                finger_x,                           # [0] x pos
                finger_y,                           # [1] y pos
                random.randint(4, 8),               # [2] starting radius
                random.uniform(-3, 3),              # [3] velocity x
                random.uniform(-3, 3),              # [4] velocity y
                255                                 # [5] starting alpha (opacity)
            ])

    # Fill canvas with a black background
    screen.fill((0, 0, 0))

    # Create a temporary surface to handle transparent particle blending
    particle_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    # 5. Fixed Update and Draw Particles Loop
    for p in particles[:]:
        p[0] += p[3]  # Update X position by adding velocity X
        p[1] += p[4]  # Update Y position by adding velocity Y
        p[5] -= 8     # Fade out alpha (opacity)

        # If completely faded, remove the particle
        if p[5] <= 0:
            particles.remove(p)
            continue

        # Draw an orange particle with fading transparency
        color = (255, random.randint(80, 140), 20, int(p[5]))
        pygame.draw.circle(particle_surface, color, (int(p[0]), int(p[1])), int(p[2]))

    screen.blit(particle_surface, (0, 0))
    pygame.display.flip()
    clock.tick(60)  # Caps framework at 60 FPS

# Clean up resources
cap.release()
cv2.destroyAllWindows()
pygame.quit()
sys.exit()
