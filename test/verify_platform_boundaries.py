"""Verify the three moving-platform references with real Pygame Zero actors."""

from operator import index
from unittest.mock import patch

import pygame

from verify_enemy_ai import load_game


def verify_landing():
    game = load_game("PyG6-Stay-on-the-Platform.py")
    game.alien.x = game.plat.centerx
    game.alien.top = game.plat.bottom - 1
    game.alien.yspeed = -2
    game.update()
    assert not game.alien.onground and game.alien.yspeed < 0

    game.alien.x = game.plat.centerx
    game.alien.bottom = game.plat.top - 1
    game.alien.yspeed = 4
    game.update()
    assert game.alien.onground and game.alien.yspeed == 0
    assert game.alien.bottom == game.plat.top + 1

    game.plat.width = 20
    game.update()
    assert game.plat.width == 20
    game.draw()


def verify_respawn():
    game = load_game("PyG6-Platformer-Game.py")
    game.alien.top = game.HEIGHT + 1
    game.alien.xspeed = 3
    game.alien.yspeed = 24
    game.update()
    assert game.alien.center == game.alien.spawn
    assert (game.alien.xspeed, game.alien.yspeed, game.alien.onground) == (0, 0, False)

    game.alien.center = game.diamond.center
    game.update()
    assert game.gameOver
    game.draw()


def verify_recycling():
    def rightmost_integer(lower, upper):
        assert index(lower) <= index(upper)
        return index(upper)

    with patch("random.randint", side_effect=rightmost_integer):
        game = load_game("PyG6-Falling-Jump.py")
        assert all(0 <= platform.left < platform.right <= game.WIDTH for platform in game.platforms)
        recycled = game.platforms[0]
        # Pyodide's rectangle exposes the fixed width as a float.
        recycled.width = float(game.PLATFORM_WIDTH)
        recycled.y = game.HEIGHT + 1
        game.update()
        assert recycled.bottom == 0 and recycled.right == game.WIDTH

    game.alien.top = game.HEIGHT + 1
    game.update()
    assert game.gameOver
    position = game.alien.pos
    game.update()
    assert game.alien.pos == position
    game.draw()


if __name__ == "__main__":
    pygame.init()
    try:
        verify_landing()
        verify_respawn()
        verify_recycling()
        print("All three platform reference contracts passed.")
    finally:
        pygame.quit()
