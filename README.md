# Spinning Rainbow Flower

A rainbow flower that draws itself in pure Python. 16 petals, 8 layers each, then it spins.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys + math

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **spinning_rainbow_flower.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("spinning_rainbow_flower", every=1)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
Each petal is a sine curve drawn in 8 layers of different sizes, and the 16 petals share the color wheel. Python draws it slowly, petal by petal, then clears and redraws the finished flower with a tiny rotation on every frame, which makes it spin.

## Follow
Instagram: @codingwithvishesh

## Settings (top of main.py)
- `STEP`: points drawn before the screen refreshes (smaller = slower, smoother drawing)
- `DELAY`: pause after every refresh (bigger = slower drawing on screen)
- `SPIN_FRAMES`: how long the finished flower spins (150 frames = 5 seconds)
- `SPEED`: degrees of rotation per frame while spinning
- `PETALS`, `LAYERS`, `LENGTH`, `WIDTH`, `POINTS`: shape of the flower
- `recorder.redraw_mode(True)` is needed for the spinning part, because the flower is cleared and drawn again on every frame
