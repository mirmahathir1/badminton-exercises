# Badminton Exercise Library

Open `index.html` in a browser. Each exercise is a short looping clip with cues, reps, and a link back to that moment in the original Badminton Insight video.

## Layout
- `index.html`: the page (loads `data.js` and `clips/`)
- `clips/<category>/<exercise>.mp4|.jpg`: clips and poster frames
- `tools/exercises.json`: the source of truth: names, cues, reps and clip timestamps
- `tools/cut.py`: cuts clips from `work/source/` and regenerates `data.js`
- `tools/qa.py`: contact sheets for checking clip boundaries (`work/qa/`)
- `work/`: downloaded source videos, frames and QA sheets (git-ignored)

## Changing a clip
Edit its `segments` in `tools/exercises.json`, then run:

    python3 tools/cut.py <category>/<exercise-id>     # e.g. core/v-sits
    .venv/bin/python3 tools/qa.py                     # optional visual check

## Filter tags
The chip rows in the top bar come from `tags` in `tools/exercises.json`. The top-level `filters` list sets the
groups (Type, Space, Equipment), the order of their chips, and whether you can pick one (`"multi": false`) or several.
Each group has an "Any" chip to clear it; groups combine, so Small space + No equipment shows exercises with both.
Tags on a category apply to all its exercises; a tag in no group shows up under "Other".
After editing tags, run `python3 tools/cut.py` to rewrite `data.js` (no clips are re-cut).
