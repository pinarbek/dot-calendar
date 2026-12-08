# Re-shooting the promo video

`record-promo.py` drives the live site with Playwright and records what it does. Nothing is
generated or faked: every tap, every letter typed and every drag in the film is the real
app running. That means a new cut costs a script edit and a few minutes, not a reshoot.

The finished files live beside the repository, in `dot-calendar-video/`, and on the NAS
under `olaCreative/dot-calendar/video`. They are deliberately not committed here: the video
is ~60MB of binaries and would weigh on every clone forever. These scripts are committed,
because they are what can rebuild it.

## Running it

```bash
python3 -m venv venv
venv/bin/pip install playwright
venv/bin/playwright install chromium
venv/bin/python tools/record-promo.py
```

It writes a WebM. To get an MP4 without installing anything, use the ffmpeg that CapCut and
Topaz already ship:

```bash
FF="/Applications/Topaz Video AI.app/Contents/MacOS/ffmpeg"
"$FF" -ss <load-in seconds, the script prints it> -i raw/*.webm \
  -vf "fps=30,scale=1080:1440:flags=lanczos" \
  -c:v h264_videotoolbox -allow_sw 1 -b:v 10M -profile:v high \
  -pix_fmt yuv420p -movflags +faststart promo.mp4
```

`-allow_sw 1` matters: without it the hardware encoder refuses with an unhelpful error.

## What to change

**The story.** Each scene is a `beat(...)` block in order. Add, remove or reorder them. The
current cut follows one woman's December, and every feature appears because the story needs
it rather than because a list demanded it: the meeting moves from Wednesday to Thursday, so
the drag is shown; its hour changes, so editing is shown. Keep that principle — a feature
with no reason to appear is what made the first cut dull.

**The pacing.** `BEAT` at the top holds each scene's length in seconds. These were set to
match a narration line each. The script warns when a scene overruns its slot; when it does,
either lengthen the beat or trim the actions inside it.

**The frame.** `W, H` — currently 1080×1440, the owner's 3:4. At this size the app uses its
desktop layout, which fills the frame; a phone-shaped viewport leaves the month too small.

**The words.** `narration-tr.txt` holds the lines. Record the voice first, measure each
line, then set `BEAT` from those measurements — not the other way round. Doing it backwards
is how 172 Magnific credits were wasted on narration that a later cut discarded.

## Things learned the hard way

- **The colour palette hides when a category is picked** (`curCat ? hidden : visible`). To
  film the palette, leave the note personal. A whole cut was shot clicking invisible dots.
- **Percentage padding breaks outside its parent.** The drag ghost is cloned onto `body`,
  where `padding: 9%` resolves against the window instead of the day and the sticker
  balloons. The script freezes padding, font-size and line-height at their real values.
- **Nothing should sit still for more than about two seconds.** The first cut held a static
  calendar for ten seconds at the open and eight at the close.
- **End on December, not on today's month.** Past days are black, and a month of black
  circles is a poor last frame.
- **Trim the page load.** Recording starts before the app paints, so the first frames catch
  a flash of the light theme. The script prints the load-in length to cut off.
