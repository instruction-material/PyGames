"""Worked PyGames Classroom reference: Alien Catch.

Derived from the course's pinned original at abc7a6c6cb9bc991b37ca6eb239f3d418185b09f.
"""

import sys
import time

import pgzrun

mod = sys.modules['__main__']

WIDTH = 700
HEIGHT = 200

alien = mod.Actor('alien', (15, HEIGHT / 2))
EASY_SPEED = 5
HARD_SPEED = 8
starting_speed = EASY_SPEED
alien.xspeed = starting_speed
target = mod.Rect((WIDTH / 2 - 35, HEIGHT / 2 - 30), (70, 70))
score = 0
lives = 3
gameState = "start"


def draw():
    mod.screen.clear()
    if gameState == "play":
        mod.screen.draw.filled_rect(target, (200, 10, 10))
        alien.draw()
        mod.screen.draw.text(
            "Score: " + str(score),
            center=(50, 30),
            fontsize=30,
            color=(255, 255, 255),
        )
        mod.screen.draw.text(
            "Lives: " + str(lives),
            center=(650, 30),
            fontsize=30,
            color=(255, 255, 255),
        )
    elif gameState == "start":
        mod.screen.draw.text(
            "1: Easy   2: Hard\nPress Enter to start",
            center=(WIDTH / 2, HEIGHT / 2),
            fontsize=40,
            color=(255, 255, 255),
        )
    else:
        mod.screen.draw.text(
            f"Final score: {score}\nPress Enter to play again",
            center=(WIDTH / 2, HEIGHT / 2),
            fontsize=40,
            color=(255, 255, 255),
        )


def on_key_down(key):
    global score, lives, starting_speed

    # Hard: select difficulty before starting a new round.
    if gameState in ("start", "end"):
        if key == mod.keys.K_1:
            starting_speed = EASY_SPEED
        elif key == mod.keys.K_2:
            starting_speed = HARD_SPEED

    if key == mod.keys.SPACE and gameState == "play":
        currentSpeed = alien.xspeed
        alien.xspeed = 0

        if alien.colliderect(target):
            score += 1
            alien.xspeed += currentSpeed + 1
        else:
            lives -= 1
            alien.xspeed = currentSpeed

        time.sleep(1)
        alien.x = 0


def update():
    global gameState, lives, score
    if gameState == "start" or gameState == "end":
        if mod.keyboard.RETURN or mod.keyboard.kp_enter:
            gameState = "play"
            lives = 3
            score = 0
            alien.x = 0
            alien.xspeed = starting_speed

        if mod.keyboard.escape:
            quit()
    else:
        if alien.x >= WIDTH:
            alien.x = 0
            lives -= 1

        if lives <= 0:
            gameState = "end"

        alien.x += alien.xspeed


pgzrun.go()
