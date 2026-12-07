"""Worked PyGames Classroom reference: Jewel Catch.

Derived from the course's pinned original at abc7a6c6cb9bc991b37ca6eb239f3d418185b09f.
"""

import random
import sys

import pgzrun

mod = sys.modules['__main__']

WIDTH = 520
HEIGHT = 520

spaceship = mod.Actor("spaceship", (WIDTH / 2, 450))

gems = []
yStart = -500
for i in range(5):
    gem = mod.Actor("diamond_s", (random.randint(100, 500), yStart))
    gem.xspeed = random.randint(1, 3)
    if random.randint(0, 1) == 1:
        gem.xspeed *= -1
    yStart += 100
    gems.append(gem)

yStart = -500
bombs = []
for i in range(4):
    bomb = mod.Actor("bomb", (random.randint(100, 500), yStart))
    bomb.xspeed = random.randint(1, 3)
    if random.randint(0, 1):
        bomb.xspeed *= -1
    yStart += 80
    bombs.append(bomb)

score = 0
GEM_POINTS = 6
FAST_SCORE = 12
NORMAL_FALL_SPEED = 5
FAST_FALL_SPEED = 8


def draw():
    mod.screen.fill((255, 255, 255))
    spaceship.draw()
    mod.screen.draw.text(
        "Score: " + str(score), center=(50, 30), fontsize=30, color=(0, 0, 0)
    )

    # draw gems
    for g in gems:
        g.draw()

    # draw bombs
    for b in bombs:
        b.draw()


def moveShip():
    if mod.keyboard.right and spaceship.x < 500:
        spaceship.x += 10

    if mod.keyboard.left and spaceship.x > 20:
        spaceship.x -= 10


def checkGemCollision(gem):
    global score
    if gem.colliderect(spaceship):
        # Normal: gems award six points; the bomb handler stays at minus ten.
        score += GEM_POINTS
        gem.x = random.randint(100, 500)
        gem.y = 0
    elif gem.y > HEIGHT:
        gem.x = random.randint(100, 500)
        gem.y = 0

    if gem.left < 0 or gem.right > WIDTH:
        gem.xspeed *= -1


def checkBombCollision(bomb):
    global score

    if bomb.colliderect(spaceship):
        score -= 10
        bomb.x = random.randint(100, 500)
        bomb.y = 0
    elif bomb.y > HEIGHT:
        bomb.x = random.randint(100, 500)
        bomb.y = 0

    if bomb.left < 0 or bomb.right > WIDTH:
        bomb.xspeed *= -1


def update():
    moveShip()

    # Hard: choose the speed once per frame for both sets of objects.
    fall_speed = FAST_FALL_SPEED if score >= FAST_SCORE else NORMAL_FALL_SPEED
    for g in gems:
        g.y += fall_speed
        g.x += g.xspeed
        checkGemCollision(g)

    for b in bombs:
        b.y += fall_speed
        b.x += b.xspeed
        checkBombCollision(b)


pgzrun.go()
