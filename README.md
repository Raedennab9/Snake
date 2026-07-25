# Snake

A classic snake game with textured graphics, sound effects, and background music. It comes in three flavors that all share the same assets:

- **Desktop** — `snake/snake2.py`, built with [pygame](https://www.pygame.org/)
- **Browser** — `index.html`, playable straight from GitHub Pages
- **Streamlit** — `streamlit_app.py`, deployable on Streamlit Community Cloud

## How to play

- **Arrow keys** — steer the snake
- Eat apples to grow and score points (+10 each)
- Don't hit the walls or your own tail!
- On game over: **R** to restart (desktop also supports **Q** to quit)

## Play in the browser (GitHub Pages)

One-time setup: in the repo go to **Settings → Pages**, set **Source** to *Deploy from a branch*, pick branch **main** and folder **/ (root)**, and save. A minute later the game is live at:

```
https://raedennab9.github.io/Snake/
```

## Run on Streamlit

Locally:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

On [Streamlit Community Cloud](https://share.streamlit.io): click **New app**, choose this repo, branch `main`, and main file `streamlit_app.py` — no other configuration needed.

## Run the desktop version

```bash
pip install -r requirements.txt
python snake/snake2.py
```

## Project layout

```
index.html         # browser version of the game (used by GitHub Pages and Streamlit)
streamlit_app.py   # Streamlit app that embeds the browser version
snake/
├── snake2.py      # desktop (pygame) version
├── Assets/        # images, sounds, and music shared by all versions
└── extra_assets/  # spare art (sprite pack, parallax forest background)
```
