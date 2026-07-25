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

Clicking `index.html` here on GitHub only shows its source — GitHub's file viewer never runs HTML. To actually play it, the file has to be served by GitHub Pages, which takes a one-time setup:

1. Go to **Settings → Pages** in this repository.
2. Under **Source**, choose *Deploy from a branch*.
3. Pick branch **main** and folder **/ (root)**, then **Save**.

A minute later the game is live at:

```
https://raedennab9.github.io/Snake/
```

(This switch can only be flipped by a repository admin in the web UI — GitHub does not let Actions workflows enable Pages on your behalf.)

## Run on Streamlit

Locally:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

On [Streamlit Community Cloud](https://share.streamlit.io): click **New app**, choose this repo, branch `main`, and main file `streamlit_app.py` — no other configuration needed.

## Run the desktop version

```bash
pip install -r snake/requirements.txt
python snake/snake2.py
```

The desktop game's pygame dependency is listed separately from the root
`requirements.txt` on purpose: Streamlit Community Cloud installs the root
file, and pygame does not install on its servers (nor is it needed there).

## Project layout

```
index.html           # browser version of the game (used by GitHub Pages and Streamlit)
streamlit_app.py     # Streamlit app that embeds the browser version
requirements.txt     # deps for the Streamlit app (this is what Streamlit Cloud installs)
snake/
├── snake2.py        # desktop (pygame) version
├── requirements.txt # deps for the desktop version
├── Assets/          # images, sounds, and music shared by all versions
└── extra_assets/    # spare art (sprite pack, parallax forest background)
```
