import time
import os

# ============================================================
# EDIT YOUR LYRICS AND TIMINGS HERE
# ============================================================
#
# Format:
# (START_TIME, TYPING_SPEED, "LYRIC")
#
# START_TIME    = when the line starts appearing
# TYPING_SPEED  = how fast THAT line is typed
#
# Smaller TYPING_SPEED = faster typing
# Larger TYPING_SPEED  = slower typing
# ============================================================

lyrics = [
    (3,  0.1, "I won't lie to you"),
    (8,  0.1, "I know he's just not right for you"),
    (12,  0.07, "And you can tell me if I'm off,but I see it on your face"),
    (12.0, 0.07, "When you say that he's the one that you want"),
    (16.0, 0.08, "And you're spending all your time in this wrong situation"),
    (19.0, 0.07, "And anytime you want it to stop"),
    (24.0, 0.08, "I know I can treat you better than he can"),
    (26.0, 0.1, "And any girl like you deserves a gentleman"),
]

# ============================================================
# SETTINGS
# ============================================================

CLEAR_SCREEN = True

# ============================================================
# PROGRAM
# ============================================================

start_time = time.time()

for lyric_time, typing_speed, text in lyrics:

    # Wait until the lyric's start time
    while time.time() - start_time < lyric_time:
        time.sleep(0.01)

    # Clear previous lyric
    if CLEAR_SCREEN:
        os.system("cls" if os.name == "nt" else "clear")

    # Type this lyric using ITS OWN speed
    for character in text:
        print(character, end="", flush=True)
        time.sleep(typing_speed)

    print()

print("\n--- Song finished ---")