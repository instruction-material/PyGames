"""Check the worked classroom changes against real Pygame Zero actors and assets."""

from contextlib import contextmanager
from pathlib import Path
import os
import sys
from types import ModuleType, SimpleNamespace
from unittest.mock import patch

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

import pygame
from pgzero import clock
from pgzero.game import PGZeroGame
from pgzero.runner import prepare_mod

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "PG-CLASSROOM-Launch-References"


@contextmanager
def program(name, *, classroom=True):
    file = REFERENCES / f"{name}-Solution.py" if classroom else ROOT / f"{name}.py"
    module = ModuleType("__main__")
    # The site shares these original assets with every classroom workbench.
    module.__file__ = str(ROOT / file.name)
    prepare_mod(module)
    with patch.dict(sys.modules, {"__main__": module}), patch.object(sys, "_pgzrun", True, create=True):
        exec(compile(file.read_bytes(), str(file), "exec"), module.__dict__)
    game = PGZeroGame(module)
    game.reinit_screen()
    try:
        module.draw()
        yield module
        module.draw()
    finally:
        clock.clock.events.clear()
        pygame.mixer.stop()


def bouncing_alien():
    with program("PyG1-Bouncing-Alien") as m:
        assert (m.xspeed, m.yspeed) == (3, 5)
        m.alien.right, m.alien.y = m.WIDTH - 1, 150
        m.update()
        assert (m.alien.right, m.xspeed, m.yspeed) == (m.WIDTH, -3, 5)
        m.alien.left, m.alien.bottom = 1, m.HEIGHT - 1
        m.update()
        assert (m.alien.left, m.xspeed, m.yspeed) == (0, 3, -5)


def apple_collector():
    with program("PyG2-Apple-Collector") as m:
        with patch.object(m.random, "randint", side_effect=min):
            m.on_mouse_down(m.apple.center)
            assert m.score == 1 and m.apple.left >= 0 and m.apple.top >= 0
        location = m.apple.pos
        m.on_mouse_down((m.WIDTH - 1, m.HEIGHT - 1))
        assert m.score == 1 and m.apple.pos == location
        with patch.object(m.random, "randint", side_effect=max):
            m.on_mouse_down(location)
            assert m.score == 2 and m.apple.right <= m.WIDTH and m.apple.bottom <= m.HEIGHT


def asteroid_dodge():
    with program("PyG3-Asteroid-Dodge") as m:
        ids = [id(rock) for rock in m.rocks]
        old_y = [rock.y for rock in m.rocks]
        m.moveRocks()
        assert [rock.y - y for rock, y in zip(m.rocks, old_y)] == [7, 8, 9]
        m.rocks[0].pos = 50, m.HEIGHT + 1
        m.update()
        assert m.lives == 3 and m.rocks[0].y == 0
        m.rocks[0].pos = m.rocket.pos
        m.update()
        assert m.lives == 2 and m.rocks[0].y < 10
        m.lives = 1
        m.rocks[0].pos = m.rocket.pos
        m.update()
        assert m.lives == 0
        m.draw()
        m.on_key_down(m.keys.RETURN)
        assert m.lives == 3 and m.rocket.pos == m.ROCKET_START
        assert ids == [id(rock) for rock in m.rocks]
        assert [rock.pos for rock in m.rocks] == m.ROCK_STARTS


def jewel_catch():
    with program("PyG4-Jewel-Catch") as m:
        def fall_speed(score):
            m.score = score
            m.gems[2].y = -200
            m.bombs[2].y = -200
            m.update()
            return (m.gems[2].y + 200, m.bombs[2].y + 200)

        assert fall_speed(m.FAST_SCORE - 1) == (5, 5)
        assert fall_speed(m.FAST_SCORE) == (8, 8)
        m.score = 0
        for gem in m.gems[:2]:
            gem.pos = m.spaceship.pos
            m.checkGemCollision(gem)
        assert m.score == 12
        m.bombs[0].pos = m.spaceship.pos
        m.checkBombCollision(m.bombs[0])
        assert m.score == 2
        m.gems[0].y = m.HEIGHT + 1
        m.checkGemCollision(m.gems[0])
        assert m.score == 2 and m.gems[0].y == 0


def keep_up():
    with program("PyG5-Keep-Up") as m:
        start = m.ball.pos
        def distance(gravity):
            m.GRAVITY = gravity
            m.ball.pos = start
            m.ball.xspeed = m.ball.yspeed = 0
            for _ in range(10):
                m.update()
            return m.ball.y - start[1]

        assert distance(0.2) > distance(0.1) > 0
        m.on_mouse_down((m.WIDTH - 1, 0), m.mouse.LEFT)
        assert m.score == 0
        m.on_mouse_down(m.ball.center, m.mouse.LEFT)
        assert m.score == 1 and m.ball.yspeed == -3
        m.ball.bottom = m.HEIGHT - 1
        m.ball.yspeed = 5
        m.update()
        assert m.ball.pos == start and m.ball.xspeed == m.ball.yspeed == 0


def platformer():
    with program("PyG6-Platformer-Game") as m:
        p = m.extra_platform
        assert p in m.platforms
        directions = set()
        for _ in range(90):
            m.update()
            directions.add(p.xspeed)
            assert p.leftlimit <= p.left and p.right <= p.rightlimit
        assert directions == {-2, 2}
        m.alien.midbottom = p.centerx, p.top + 2
        m.alien.yspeed = -4
        m.update()
        assert not m.alien.onground
        m.alien.midbottom = p.centerx, p.top - 1
        m.alien.yspeed = 3
        m.update()
        assert m.alien.onground and abs(m.alien.bottom - p.top) <= 1
        m.keyboard = SimpleNamespace(left=False, right=False, space=True)
        m.update()
        assert m.alien.yspeed < 0 and not m.alien.onground
        m.keyboard.space = False
        m.alien.top = m.HEIGHT + 5
        m.alien.yspeed = 3
        m.update()
        assert m.alien.center == m.alien.spawn and m.alien.yspeed == 0
        m.alien.pos = m.diamond.pos
        m.update()
        assert m.gameOver


def start_catch_round(m):
    with patch.object(m, "keyboard", SimpleNamespace(RETURN=True, kp_enter=False, escape=False)):
        m.update()
    assert m.gameState == "play" and m.lives == 3 and m.score == 0 and m.alien.x == 0


def alien_catch():
    with program("PyG7-Alien-Catch") as m:
        m.on_key_down(m.keys.K_2)
        start_catch_round(m)
        assert m.alien.xspeed == m.HARD_SPEED
        m.alien.x = m.WIDTH
        m.lives, m.score = 1, 4
        m.update()
        assert m.gameState == "end" and m.score == 4
        m.draw()
        m.on_key_down(m.keys.K_1)
        start_catch_round(m)
        assert m.alien.xspeed == m.EASY_SPEED
        assert m.EASY_SPEED < m.HARD_SPEED


def replay_remix():
    with program("Remix-Difficulty-and-Replay") as m:
        start_catch_round(m)
        assert m.alien.xspeed == m.STARTING_SPEED
        with patch.object(m.time, "sleep"):
            for hits in range(1, 5):
                m.alien.center = m.target.center
                m.on_key_down(m.keys.SPACE)
                assert m.score == hits
                assert m.alien.xspeed == (m.STARTING_SPEED if hits < 3 else m.FAST_SPEED)
        m.gameState = "end"
        start_catch_round(m)
        assert m.alien.xspeed == m.STARTING_SPEED


def target_shoot_rounds():
    for classroom in (False, True):
        with program("PyG8-Target-Shoot", classroom=classroom) as m:
            origin = m.ninja.pos
            m.on_key_down(m.keys.SPACE)
            m.update()
            assert m.gameState == "start" and not m.fired and m.ninja.pos == origin

            m.on_key_down(m.keys.RETURN)
            assert (m.gameState, m.targets, m.timer) == ("play", 10, 40)
            clock.tick(1.0)
            assert m.timer == 39
            m.on_key_down(m.keys.RETURN)
            clock.tick(1.0)
            assert m.timer == 38

            m.direction = "left"
            m.on_key_down(m.keys.SPACE)
            assert m.fired and m.starSpeed == -5 and m.ninjaStar.pos == m.ninja.pos
            m.direction = "right"
            m.on_key_down(m.keys.SPACE)
            assert m.fired and m.starSpeed == -5

            m.ninjaStar.pos = (0, 0)
            m.moveNinjaStar()
            assert not m.fired and m.targets == 10

            m.on_key_down(m.keys.SPACE)
            first_target = m.target.pos
            m.ninjaStar.center = m.target.center
            m.checkTargetCollision()
            assert m.targets == 9 and not m.fired and m.target.x != first_target[0]
            if classroom:
                assert m.show_hit
                clock.tick(0.51)
                assert not m.show_hit
                m.target.x = m.TARGET_RIGHT - 1
                m.move_target()
                assert m.target.x == m.TARGET_RIGHT and m.target_speed < 0
                m.target.x = m.TARGET_LEFT + 1
                m.move_target()
                assert m.target.x == m.TARGET_LEFT and m.target_speed > 0

            m.on_key_down(m.keys.SPACE)
            m.ninja.pos = 75, 150
            m.timer = 0
            m.update()
            assert m.gameState == "end" and not m.fired
            m.on_key_down(m.keys.SPACE)
            clock.tick(1.1)
            assert not m.fired and m.timer == 0 and m.targets == 9
            m.draw()

            m.on_key_down(m.keys.RETURN)
            assert (m.gameState, m.targets, m.timer) == ("play", 10, 40)
            assert not m.fired and m.starSpeed == 0 and m.ninjaStar.pos == m.ninja.pos == origin
            assert m.target.pos == m.positions[-1]
            if classroom:
                assert not m.show_hit and m.target_speed == 2

            m.targets = 1
            m.on_key_down(m.keys.SPACE)
            m.ninjaStar.center = m.target.center
            m.checkTargetCollision()
            m.update()
            assert m.gameState == "end" and m.targets == 0
            m.draw()
            with patch.object(m, "quit", side_effect=SystemExit, create=True):
                try:
                    m.on_key_down(m.keys.ESCAPE)
                except SystemExit:
                    pass
                else:
                    raise AssertionError("Escape did not exit the finished round")


def controls_remix():
    with program("Remix-Controls-and-Feedback") as m:
        with patch.object(m, "keyboard", SimpleNamespace(RETURN=True)):
            m.update()
        assert m.gameState == "play" and m.targets == 10 and m.timer == 40 and not m.fired
        m.on_key_down(m.keys.F)
        assert m.fired
        m.direction = "left"
        old_speed = m.starSpeed
        m.on_key_down(m.keys.SPACE)
        assert m.fired and m.starSpeed == old_speed
        m.ninjaStar.center = m.target.center
        m.checkTargetCollision()
        assert not m.fired and m.targets == 9
        m.on_key_down(m.keys.SPACE)
        assert m.fired and m.starSpeed < 0


def space_battle():
    with program("PyG9-Space-Battle") as m:
        assert m.rocket.health == 3 and m.alien.health == 20
        m.alien.health = m.FAST_PHASE_HEALTH + 1
        m.lasers.append(m.Actor("laser", center=(m.alien.x, m.alien.y + 10)))
        with patch.object(clock, "unschedule", wraps=clock.unschedule) as cancel:
            m.update()
            cancel.assert_called_with(m.alien_shoot)
        assert m.alien.health == m.FAST_PHASE_HEALTH and m.rocket.health == 3
        m.enemy_lasers.append(m.Actor("laser", center=(m.rocket.x, m.rocket.y - 10)))
        m.update()
        assert m.rocket.health == 2 and m.alien.health == m.FAST_PHASE_HEALTH
        for actor, expected in ((m.alien, "win"), (m.rocket, "lose")):
            actor.health = 0
            m.update()
            assert m.gameState == expected
            m.draw()
            m.on_key_down(m.keys.RETURN)
            assert m.gameState == "play" and not m.lasers and not m.enemy_lasers
            assert m.rocket.health == 3 and m.alien.health == 20


def space_invaders():
    with program("PyG11-Space-Invaders") as m:
        with patch.object(m, "keyboard", SimpleNamespace(RETURN=True, kp_enter=False, escape=False)):
            m.update()
        m.on_key_down(m.keys.SPACE)
        m.projectile.center = m.enemies[0][0].center
        m.checkProjectileCollision()
        assert m.hits == 1 and m.score == 5 and not m.fired
        m.fired = True
        m.projectile.center = m.shields[0].center
        m.checkShieldCollision()
        assert m.hits == 1 and not m.fired
        m.fired = True
        m.projectile.topleft = 0, 0
        m.checkProjectileCollision()
        assert m.hits == 1 and not m.fired
        m.enemies[:] = [m.enemies[0][:3]]
        m.moveAliens()
        assert all(abs(alien.xspeed) == m.FAST_SPEED for alien in m.enemies[0])
        m.on_mouse_down(m.pause.pos)
        m.on_mouse_down(m.continueButton.center)
        assert m.gameState == "play" and m.hits == 1
        m.on_mouse_down(m.pause.pos)
        m.on_mouse_down(m.restart.center)
        with patch.object(m, "keyboard", SimpleNamespace(RETURN=True, kp_enter=False, escape=False)):
            m.update()
        assert (m.hits, m.score, m.lives, m.fired) == (0, 0, 3, False)
        assert all(abs(alien.xspeed) == m.OPENING_SPEED for row in m.enemies for alien in row)


if __name__ == "__main__":
    pygame.init()
    try:
        for verify in (
            bouncing_alien, apple_collector, asteroid_dodge, jewel_catch, keep_up,
            platformer, alien_catch, replay_remix, target_shoot_rounds, controls_remix,
            space_battle, space_invaders,
        ):
            verify()
            print(f"PASS {verify.__name__}")
    finally:
        pygame.quit()
