import time
import os

os.system("cls" if os.name == "nt" else "clear")

def animate_text(text, speed=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(speed)
    print()

lyrics = [
    "And, oh, it's hard to see you, but I wish you were right here",
    "Oh, it's hard to leave you when I get you everywhere",
    "All this time, I'm thinking I'm strong enough to sink it",
    "Oh, no, I don't need you, but I miss you, come here ",
    "",
   
]

for line in lyrics:
    if line == "":
        print()
        time.sleep(0.9)
    else:
        animate_text(line)
        time.sleep(0.7)

print("\n[Done] exited with code=0")