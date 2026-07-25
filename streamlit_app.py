"""Streamlit wrapper for the browser version of the snake game.

Embeds index.html with every image and sound inlined as a data: URI,
so the app is fully self-contained and works on Streamlit Community
Cloud without any static-file setup.

Run locally with:  streamlit run streamlit_app.py
"""

import base64
import mimetypes
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).parent

# Must match the paths listed in the ASSETS object in index.html.
ASSET_FILES = [
    "snake/Assets/background.png",
    "snake/Assets/snake_head.png",
    "snake/Assets/snake_body.png",
    "snake/Assets/apple.png",
    "snake/Assets/eat_sound.wav",
    "snake/Assets/game_over_sound.wav",
    "snake/Assets/background_music.mp3",
]


@st.cache_data
def game_html() -> str:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    for rel_path in ASSET_FILES:
        mime = mimetypes.guess_type(rel_path)[0] or "application/octet-stream"
        encoded = base64.b64encode((ROOT / rel_path).read_bytes()).decode("ascii")
        html = html.replace(rel_path, f"data:{mime};base64,{encoded}")
    return html


st.set_page_config(page_title="Snake", page_icon="🐍")
st.title("🐍 Snake")
st.caption(
    "Click the game once to give it keyboard focus, then steer with the "
    "arrow keys. Press R after a game over to restart."
)
components.html(game_html(), height=620, scrolling=False)
