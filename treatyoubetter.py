import time
import os

# ==============================
# BETTER THAN HE CAN
# ==============================

song_title = "Better Than He Can"
artist = "Shawn Mendes"

# Put your lyrics here
lyrics = [
    "Cause I know I can treat you better",
    "Than he can",
    "And any girl like you deserves a gentleman",
    "Tell me, why are we wasting time",
    "On all your wasted cryin'",
    "When you should be with me instead?",
    "I know I can treat you better",
    "Better than he can...."
]

# Typing speed
typing_speed = 0.05

# Pause after each line
line_delay = 1.5


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def type_text(text):
    for character in text:
        print(character, end="", flush=True)
        time.sleep(typing_speed)
    print()


# Title
clear_screen()

print("=" * 50)
print(f"{song_title:^50}")
print(f"{artist:^50}")
print("=" * 50)

time.sleep(2)

# Display lyrics
for line in lyrics:
    type_text(line)
    time.sleep(line_delay)

print("\n" + "=" * 50)
print("                 THE END")
print("=" * 50)