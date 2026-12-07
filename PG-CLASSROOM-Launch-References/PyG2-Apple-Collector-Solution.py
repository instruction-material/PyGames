"""Worked PyGames Classroom reference: Apple Collector.

Derived from the course's pinned original at abc7a6c6cb9bc991b37ca6eb239f3d418185b09f.
"""

from math import ceil, floor
import random
import sys

import pgzrun

mod = sys.modules['__main__']

WIDTH = 500
HEIGHT = 500

apple = mod.Actor("apple", (WIDTH / 2, HEIGHT / 2))
score = 0


def draw():
    mod.screen.clear()
    apple.draw()
    mod.screen.draw.text(f"Score: {score}", (10, 10))


def on_mouse_down(pos):
    global score
    if apple.collidepoint(pos):
        # Normal: one point per hit. The draw callback reads the current score.
        score += 1
        # Hard: place the center where every edge stays in the window.
        half_width, half_height = apple.width / 2, apple.height / 2
        apple.x = random.randint(ceil(half_width), floor(WIDTH - half_width))
        apple.y = random.randint(ceil(half_height), floor(HEIGHT - half_height))


pgzrun.go()
