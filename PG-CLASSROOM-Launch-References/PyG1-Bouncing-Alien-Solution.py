"""Worked PyGames Classroom reference: Bouncing Alien.

Derived from the course's pinned original at abc7a6c6cb9bc991b37ca6eb239f3d418185b09f.
"""

import sys

import pgzrun

mod = sys.modules['__main__']

WIDTH, HEIGHT = 500, 400

alien = mod.Actor('alien')

# Normal: use the same horizontal speed at launch and at both side walls.
HORIZONTAL_SPEED = 3
xspeed = HORIZONTAL_SPEED
yspeed = 5


def draw():
    mod.screen.clear()
    alien.draw()


def update():
    global xspeed, yspeed
    alien.x += xspeed
    alien.y += yspeed

    if alien.right >= WIDTH:
        # Hard: clamp the edge before reversing.
        alien.right = WIDTH
        xspeed = -HORIZONTAL_SPEED
        mod.sounds.pop.play()
    if alien.bottom >= HEIGHT:
        yspeed = -5
        mod.sounds.pop.play()
    if alien.left <= 0:
        alien.left = 0
        xspeed = HORIZONTAL_SPEED
        mod.sounds.pop.play()
    if alien.top <= 0:
        yspeed = 5
        mod.sounds.pop.play()


pgzrun.go()
