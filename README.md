# Snake

A classic snake game built with [pygame](https://www.pygame.org/), with textured graphics, sound effects, and background music.

![Gameplay](snake/Assets/background.png)

## How to play

- **Arrow keys** — steer the snake
- Eat apples to grow and score points (+10 each)
- Don't hit the walls or your own tail!
- On game over: **R** to restart, **Q** to quit

## Requirements

- Python 3.8+
- pygame

## Setup and run

```bash
pip install -r requirements.txt
python snake/snake2.py
```

## Project layout

```
snake/
├── snake2.py        # the game
├── Assets/          # images, sounds, and music used by the game
└── extra_assets/    # spare art (sprite pack, parallax forest background)
```
