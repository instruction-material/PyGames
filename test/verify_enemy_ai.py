"""Exercise the two enemy-AI references with their real Pygame Zero assets."""
import os
from pathlib import Path
import sys
from types import ModuleType

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame
from pgzero.game import PGZeroGame
from pgzero.runner import prepare_mod


def load_game(filename):
    path = Path(__file__).resolve().parents[1] / filename
    game = ModuleType("__main__")
    game.__file__ = str(path)
    host = sys.modules["__main__"]
    sys.modules["__main__"] = game
    sys._pgzrun = True
    try:
        prepare_mod(game)
        exec(compile(path.read_bytes(), str(path), "exec"), game.__dict__)
        window = PGZeroGame(game)
        window.reinit_screen()
        game.draw()
    finally:
        sys.modules["__main__"] = host
        del sys._pgzrun
    return game


def verify_shark():
    game = load_game("PyG9-Shark-Chase.py")
    game.diver.pos = game.shark.pos = (200, 150)
    game.setTarget()
    assert (game.shark.xspeed, game.shark.yspeed) == (0, 0)

    game.shark.x += 60
    game.shark.speedMultiplier = 6
    game.setTarget()
    assert game.shark.speedMultiplier == 6
    assert (game.shark.xspeed, game.shark.yspeed) == (-6, 0)

    game.shark.pos = game.diver.pos
    game.shark.xspeed = game.shark.yspeed = 0
    game.fish[0].pos = game.diver.pos
    game.update()
    assert game.gameState == "lose"
    assert game.score == 0
    game.on_key_down(game.keys.RETURN)
    assert game.gameState == "play" and game.score == 0
    assert game.shark.speedMultiplier == 1
    game.draw()


def verify_space_battle():
    game = load_game("PyG9-Space-Battle.py")
    game.lasers.extend(game.Actor("laser", midbottom=(30, -20)) for _ in range(2))
    game.enemy_lasers.extend(
        game.Actor("laser", midtop=(30, game.HEIGHT + 20)) for _ in range(2)
    )
    game.update()
    assert not game.lasers and not game.enemy_lasers

    game.lasers.extend(
        game.Actor("laser", center=(game.alien.x, game.alien.y + 10))
        for _ in range(2)
    )
    game.enemy_lasers.extend(
        game.Actor("laser", center=(game.rocket.x, game.rocket.y - 10))
        for _ in range(2)
    )
    game.update()
    assert (game.alien.health, game.rocket.health) == (18, 1)
    assert not game.lasers and not game.enemy_lasers

    game.enemy_lasers.append(
        game.Actor("laser", center=(game.rocket.x, game.rocket.y - 10))
    )
    game.update()
    assert game.gameState == "lose"
    game.on_key_down(game.keys.RETURN)
    assert game.gameState == "play"
    assert (game.alien.health, game.rocket.health) == (20, 3)
    assert not game.lasers and not game.enemy_lasers and not game.explosions
    game.draw()


if __name__ == "__main__":
    pygame.init()
    chosen = {"shark": verify_shark, "space": verify_space_battle}[sys.argv[1]]
    try:
        chosen()
        print(f"{sys.argv[1]} reference passed")
    finally:
        pygame.quit()
