"""Worked PyGames Classroom reference: Asteroid Dodge.

Derived from the course's pinned original at abc7a6c6cb9bc991b37ca6eb239f3d418185b09f.
"""

import random
import sys

import pgzrun

mod = sys.modules['__main__']

WIDTH = 500
HEIGHT = 400

# rocket
rocket = mod.Actor('rocket', (200, 360))

# rocks
rock1 = mod.Actor('rocks', (300, 0))
rock2 = mod.Actor('rocks2', (100, -2))
rock3 = mod.Actor('rocks3', (200, -10))
rocks = [rock1, rock2, rock3]

# Normal: keep the three fall speeds one pixel apart.
BASE_FALL_SPEED = 7
ROCKET_START = rocket.pos
ROCK_STARTS = [rock.pos for rock in rocks]
lives = 3


def draw():
    mod.screen.clear()

    if lives > 0:
        rocket.draw()
        for rock in rocks:
            rock.draw()
        mod.screen.draw.text(
            "Lives: ", center=(35, 25), fontsize=30, color=(255, 255, 255)
        )
        mod.screen.draw.text(
            str(lives), center=(40, 55), fontsize=30, color=(255, 255, 255)
        )
    else:
        mod.screen.draw.text(
            "GAME OVER", center=(250, 200), fontsize=100, color=(255, 255, 255)
        )
        mod.screen.draw.text("Press Enter to restart", center=(250, 270))


def checkCollision():
    for rock in rocks:
        if rocket.colliderect(rock):
            resetRock(rock)
            return True
    return False


def moveRocket():
    rocket.image = 'rocket'

    if mod.keyboard.left:
        rocket.image = 'rocket-left'
        if rocket.x > 40:
            rocket.x -= 7

    if mod.keyboard.right:
        rocket.image = 'rocket-right'
        if rocket.x < 460:
            rocket.x += 7


def moveRocks():
    for i, rock in enumerate(rocks):
        rock.y += BASE_FALL_SPEED + i
        rock.angle += 1
        if rock.y > HEIGHT:
            resetRock(rock)


def resetRock(rock):
    rock.x = random.randint(50, WIDTH - 50)
    rock.y = 0


def on_key_down(key):
    global lives
    # Hard: restart the same actors after game over.
    if key == mod.keys.RETURN and lives == 0:
        lives = 3
        rocket.pos = ROCKET_START
        rocket.image = "rocket"
        for rock, position in zip(rocks, ROCK_STARTS):
            rock.pos = position
            rock.angle = 0


def update():
    global lives
    if lives <= 0:
        return

    if checkCollision():
        lives -= 1
        if lives == 0:
            return

    moveRocket()
    moveRocks()


pgzrun.go()
