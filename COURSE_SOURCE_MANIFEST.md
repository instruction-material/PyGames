# Course Source Manifest

Canonical source repository: `PyGames`

## Mapped Catalog Courses

- `pygames`: PyGames
- `pygames-classroom`: PyGames: Classroom Edition

## Verification Gate

- Run `./verify-course-source.sh` from this repository root before treating the source pack as ready.
- The verification gate checks for this manifest, the source backlog ledger, source-like files, removed Replit metadata, and any repo-specific readiness files.
- Project-specific unit tests or build commands should still be run inside individual project folders when a project includes its own test harness.

## Authored Classroom Starters

- `Check-in-2-Starter.py`: newly authored starter for gravity, friction, and platforms.
- `Check-in-3-Starter.py`: newly authored starter for system control, projectiles, and enemy AI.

These two files were built from the current lesson objectives and the existing
solution files. They are teaching starters, not recovered copies of unavailable
legacy files.

## Classroom launch references

`PG-CLASSROOM-Launch-References` contains the twelve worked Normal and Hard
examples for the classroom launch projects and remixes. The course IDE imports
each reference into a separate workspace and supplies the original game assets.
For native execution, copy the selected reference next to the repository’s
`images`, `sounds` and `music` directories and run it with Python and Pygame Zero.

Run `python test/verify_classroom_launch.py` after installing the existing pinned
native requirements. The checks use native actors, drawing and scheduling with
headless SDL and controlled scene states.

## Active Catalog Targets

| Folder |
| --- |
| `PG-CORE-Light-Control` |
| `images` |
| `music` |
| `PG-01-pyg0-setup-editors-and-asset-workflow-supplemental-2` |
| `PG-02-pyg0-setup-editors-and-asset-workflow-supplemental-3` |
| `PG-03-pyg1-object-oriented-programming-actors-supplemental-2` |
| `PG-04-pyg1-object-oriented-programming-actors-supplemental-3` |
| `PG-05-pyg2-event-handling-supplemental-2` |
| `PG-06-pyg2-event-handling-supplemental-3` |
| `PG-07-pyg3-object-oriented-programming-advanced-actors` |
| `PG-08-pyg3-object-oriented-programming-advanced-actors` |
| `PG-09-pyg4-managing-multiple-objects-collectibles-supplemental-2` |
| `PG-10-pyg4-managing-multiple-objects-collectibles-supplemental-3` |
| `PG-11-check-in-1-actors-events-zrects-collectibles-supplemental-2` |
| `PG-12-check-in-1-actors-events-zrects-collectibles-supplemental-3` |
| `PG-13-pyg5-physics-supplemental-2` |
| `PG-14-pyg5-physics-supplemental-3` |
| `PG-15-pyg6-managing-multiple-objects-obstacles-and-surfaces-supplemental-2` |
| `PG-16-pyg6-managing-multiple-objects-obstacles-and-surfaces-supplemental-3` |
| `PG-17-check-in-2-gravity-friction-platforms-supplemental-2` |
| `PG-18-check-in-2-gravity-friction-platforms-supplemental-3` |
| `PG-19-pyg7-levels-and-system-control-supplemental-2` |
| `PG-20-pyg7-levels-and-system-control-supplemental-3` |
| `PG-21-pyg8-game-elements-projectiles-supplemental-2` |
| `PG-22-pyg8-game-elements-projectiles-supplemental-3` |
| `PG-23-pyg9-game-elements-enemy-ai-supplemental-2` |
| `PG-24-pyg9-game-elements-enemy-ai-supplemental-3` |
| `PG-25-check-in-3-system-control-projectiles-enemy-ai-supplemental-2` |
| `PG-26-check-in-3-system-control-projectiles-enemy-ai-supplemental-3` |
| `PG-27-pyg10-ninja-versus-alien-supplemental-2` |
| `PG-28-pyg10-ninja-versus-alien-supplemental-3` |
| `PG-29-pyg11-space-invaders-supplemental-2` |
| `PG-30-pyg11-space-invaders-supplemental-3` |
| `PG-31-pyg12-master-project-supplemental-2` |
| `PG-32-pyg12-master-project-supplemental-3` |
| `PG-33-applied-studio-17-images-supplemental-2` |
| `PG-34-applied-studio-17-images-supplemental-3` |
| `sounds` |

## Prepared Core Packs

| Folder | Purpose | Current mapping |
| --- | --- | --- |
| `PG-CORE-Workspace-and-Assets` | Window configuration and self-contained PNG layout | Proposed replacement for the setup activity's asset-only `music` target |
| `PG-CORE-Image-Anchors` | Image anchors, full sprite bounds, and mouse input | Proposed replacement for the images studio's asset-only `images` target |
| `PG-CORE-Arena-Capstone` | Integrated actors, input, collections, physics, surfaces and round state | Proposed replacement for the capstone's asset-only `sounds` target |

Each pack has a shared reading and separate runnable starter/reference roles.
The selected role includes all Python modules, unchanged original alien PNG,
pinned native requirements, contracts, and a blank observations record.
Completing a starter changes only its declared task module.

These programs are newly authored from the course objectives. The original
`PyG0-Template.py` remains a valid empty Pygame Zero script. The original
`PyG12-Master-Project.py` remains the open-ended Juni brief; Arena Delivery is
one newly authored integrated example, not a recovered Juni solution. All 46
original top-level Juni programs, existing 34 generated pairs, shared media,
and `assets.zip` remain available. Golf's shot guards, slow-goal latch and bounded round reset follow its lesson.
Its stroke count is rendered after the course actors.

The native CI gate checks twelve starter/completion/reference/regression
profiles with Python 3.12 and actual Pygame Zero/SDL loops. Retained evidence
separates posted keyboard/mouse events from controlled terminal-state checks.
Passing native checks does not establish browser import, consent, persistence
or export. Those require the application integration's own acceptance.

The three new packs remain in the backlog ledger until the application links
both immutable roles, provides their complete readings, imports their binary
asset with consent, and verifies save/reopen/export. The asset roots above
remain the current catalog targets until that integration is accepted.

## Source Inventory

- Top-level tracked folders: 42
- Active linked folders: 37
- Ledgered prepared/support folders: 5
- Source-like files: 207

## Golf Reference Checks

`python test/verify_golf.py --output output/core-projects/golf` runs the actual
Golf program with Pygame Zero, SDL mouse/key events and unchanged image assets.
It checks right-click refusal, both signed speed guards, a single accepted shot,
input outside play, and restart cancellation of the delayed next round.
Separately labelled controlled checks cover 100 round placements, wall bounds,
fast and distant goal rejection, and one-time slow-goal handling. A disposable
button-filter regression must fail the same native event check. The evidence
retains process logs, state records and screenshots; it does not certify the
application's import, save/reopen or export path.

`python test/verify_light_control.py --output output/core-projects/light-control` checks the bulb image and number of active buzz channels through contact, separation and re-entry.

Run `python test/verify_enemy_ai.py shark` and `python test/verify_enemy_ai.py space` for the enemy AI references. These checks use the real game assets and cover targeting, adjacent projectile removal, scoring, and restart.
