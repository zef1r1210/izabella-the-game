# IZABELLA: THE GAME

A two-minute pixel film about my life, told as a video game: Bishkek, maths in colour, my first program at 13, Akylman on Issyk-Kul, friends, NASA Space Apps, research, dance.

**Watch in the browser:** https://zef1r1210.github.io/izabella-the-game/

[![Title screen of the film](poster.jpg)](https://zef1r1210.github.io/izabella-the-game/)

## How it works

There is no video editor and no game engine. Every frame is drawn by code on an HTML canvas, then joined into a video.

| File | What it does |
| --- | --- |
| `src/rig.js` | Characters: joints, faces, hair, costumes, spring motion |
| `src/main.js` | Scenes, dance choreography, transitions, photos, dialogue |
| `src/port.js` | Backgrounds: mountains, city, school, stage helpers |
| `src/font.js` | Pixel font |
| `src/sched.py` | Matches every scene to the voice lines |
| `src/audio.py` | Synthesises the music and sound effects, mixes in the voice |
| `src/render.py` | Renders frames with headless Chromium and ffmpeg |

## Build

Needs Python 3 with `numpy`, `scipy`, `opencv-python` and `playwright`, plus `ffmpeg`.

```
cd src
python build.py                      # makes film.html
python audio.py                      # makes a.wav
python render.py v 0 2875 video.mp4  # renders all frames
ffmpeg -i video.mp4 -i a.wav -c:v copy -c:a aac film.mp4
```

The original photos are not in this repository, because they show other people. They belong in `src/imgs.js`, as `const IM = { name: "data:image/jpeg;base64,..." }`.

## Credits

- Idea, life story, photos and direction: Izabella Zhusupova
- Code, animation, music and most of the script: made with Claude, an AI tool by Anthropic
- Voice: synthetic
