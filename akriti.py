import tkinter as tk
import time
import math

# ==============================
# BIG I LOVE YOU HEART
# ==============================

WIDTH = 1000
HEIGHT = 700

root = tk.Tk()
root.title("I LOVE YOU ❤️")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg="black")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black",
    highlightthickness=0
)
canvas.pack(fill="both", expand=True)

# Heart equation
def heart_point(t, scale=20):
    x = 16 * math.sin(t) ** 3
    y = (
        13 * math.cos(t)
        - 5 * math.cos(2 * t)
        - 2 * math.cos(3 * t)
        - math.cos(4 * t)
    )

    return x * scale, -y * scale


# Generate points inside the heart
points = []

for y in range(-260, 261, 25):
    for x in range(-400, 401, 25):

        # Check whether point is inside heart
        xx = x / 20
        yy = -y / 20

        value = (
            (xx**2 + yy**2 - 1)**3
            - xx**2 * yy**3
        )

        if value <= 0:
            points.append((x, y))


# Shuffle-like sequential order
# Center first, then outward
center_x = 0
center_y = 0

points.sort(
    key=lambda p: math.sqrt(
        (p[0] - center_x) ** 2 +
        (p[1] - center_y) ** 2
    )
)


# Title
canvas.create_text(
    WIDTH // 2,
    50,
    text="❤️",
    fill="red",
    font=("Arial", 35, "bold")
)

canvas.create_text(
    WIDTH // 2,
    100,
    text="I LOVE YOU",
    fill="white",
    font=("Arial", 28, "bold")
)


# Starting position
start_x = WIDTH // 2
start_y = HEIGHT // 2 + 30


# Add text one by one
for x, y in points:

    canvas.create_text(
        start_x + x,
        start_y + y,
        text="I LOVE YOU",
        fill="red",
        font=("Arial", 10, "bold")
    )

    root.update()

    time.sleep(0.025)


# Final message
canvas.create_text(
    WIDTH // 2,
    HEIGHT - 45,
    text="❤️ I LOVE YOU ❤️",
    fill="white",
    font=("Arial", 25, "bold")
)

root.mainloop()