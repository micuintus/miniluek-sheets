---
name: miniluek-sheets
description: |
  Generate printable A4 worksheets for the miniLÜK control box in preschool mode (the open box
  lies on the sheet), each with a working control pattern. Use when someone wants their own
  miniLÜK exercises: counting, dice, fingers, comparing, numerals, number path, ten-frame,
  one more, addition to seven, take-away, letters, first sounds, short words, AB patterns, shapes,
  odd one out, places on a map, or any picture matching, themed with princesses, animals or
  other pictures. Includes Nia’s Picture Atlas, 46 finished picture pages in English and German.
---

# miniLÜK sheets

Each sheet is one A4 landscape page: numbered clues on top, the answer grid at the bottom
under the clear lid (box hinge on the lower paper edge), the control pattern in between. The
child puts tile *n* on the picture that answers task *n*, closes the box, turns it over so that
the hinge is at the top, opens it and compares the tile backs with the printed pattern.

Requires Python 3.9+ and Pillow. Run from this skill directory. Print A4 landscape at 100%.
Always inspect the preview PNGs before handing over a PDF.

## Nia’s Picture Atlas

Use the Atlas by default for illustrated twelve-tile play. `presets/atlas/research.md` lists what each
page practises, what to try away from the page and the sources. The original course below still
supports custom JSON.

```bash
python3 scripts/atlas.py --check
python3 scripts/atlas.py -o Atlas-en.pdf --previews atlas/
python3 scripts/atlas.py --language de --only 1,10,41 -o First-de.pdf
python3 scripts/atlas.py --extras -o Atlas-HowTo-en.pdf
```

46 pages in four steps: look and count to six (1–11), first sounds, letters and numerals (12–23), up
to ten and the whole alphabet (24–35), first words and sums (36–46). The set has no solutions and no
introduction: the control pattern on each page is enough. `--extras` makes seven separate pages: cover, rules, a star
map for choosing a page, two pages on the skills, paper tiles and the fit test. `--name` puts a child’s name on the cover
and the star map. Keep such copies private. `--only` takes page numbers or names such as `picnic`.

Read the questions on pages 2, 16 and 38 aloud. Pages 10, 36 and 46 tell one story with a missing word
at each number: read it through once, then pause at the gaps. Addition starts on page 37 (totals 2–5) and
goes to seven on page 45. Page 39 asks for the hidden part of five, page 41 counts on along a path of ten.
`atlas.py --check` also refuses a word whose letters, or a numeral, no earlier page has shown.

Use the number beside a picture to choose the tile. On pages with pink circles and blue squares the answer
has the same shape and colour. Gold-rimmed numbers use all twelve answers. Leave the tiles in place for a
break after six. Only check the full box.

Texts and paintings live in `presets/atlas/book.json`, the exercises in `scripts/atlas_book.py`, the
positions on each painting in `scripts/atlas_scenes.py`. In a story line the missing word stands in braces.
In titles and tasks a page name in braces becomes its number.

## Original twelve-task sets

```bash
python3 scripts/miniluek.py check presets/numbers/numbers.json     # validate a set
python3 scripts/miniluek.py build presets/numbers/numbers.json -o sheets.pdf --previews previews/
python3 scripts/miniluek.py fit-test -o fit.pdf [--language de]      # does the box line up?
python3 scripts/miniluek.py kinds                                    # available pictures
```

`build` options: `--only S2,S5` (subset), `--key` (append an answer key), `--fit` (prepend the
fit test), `--fingers index|thumb` (finger habit). Tell the user to print at **100 % / actual size**, landscape, ideally in colour.
Always look at the preview PNGs before handing over a PDF.

### Writing a twelve-task sheet set

Three lanes ship as presets, each in English and German:

- `presets/numbers/numbers.json` (German `zahlen.json`): 27 sheets. Thirteen plain sheets S1–S13
  along the early-math progression, each followed by its circus sheet C1–C13, plus the
  take-away party C14. Order: `presets/numbers/teaching-order.md`; sources per design choice:
  `presets/numbers/research.md`.
- `presets/letters/letters.json` (German `buchstaben.json`): 12 sheets. Six plain sheets A1–A6,
  M2–M6 each reviewing A2–A6 the other way round or with new words, plus M7 (picture to word). Order and sources in
  `presets/letters/`.
- `presets/logic/logic.json` (German `logik.json`): four ice-palace sheets, AB patterns, shapes,
  odd one out and places in a 3 × 3 grid, each after the same idea with objects. Order and
  sources in `presets/logic/`.

A set is JSON (see a preset; every field in `references/spec.md`).
Per sheet: `title`, optional `goal` (small grey line for adults) and `prompt`, `theme`,
`rule`, and exactly **12 tasks**. Run `check` after every edit.

- **Matching** (`{"type": "pair", "pairs": [["princess", "cupcake"], ["frog", "crown"]]}`):
  pairs run left to right only, tasks are written `"kind:n"` and the answer is the right-hand
  picture with the same count. With counts 1–6 use two pairs: tasks 1–6 and their answers get
  pink frames, tasks 7–12 and theirs blue, so the only other answer with the right number has
  the other colour. When both pairs start with the same kind, mark the second `"numeral:3@1"`.
- **Same thing** (`{"type": "same"}`): the answer is the same picture and count in the
  answer layout. **One more** (`{"type": "plus_one"}`): the equal set is the intended lure.
- **Comparing** (`{"type": "more"}`): tasks written `"dog:4|cat:1"`; the answer is the
  character with more. Use 12 different characters, each wins once and loses once, so every
  loser is a lure elsewhere; start with differences of at least 2 : 1. `"show": "numeral"`
  draws numbers instead of dots.
- All 12 answers must differ, and no answer may repeat another task's picture (that copy would
  be the easiest wrong match); `check` and `build` stop otherwise. `plus_one` sheets are exempt:
  there the equal set is the intended lure.
- Kinds: any picture from `kinds`, plus `princess` (drawn full-body figures), `dice`,
  `numeral`, `fingers` (left hand first; with `"fingers": "index"` or `"thumb"` one to three start
  there; four has no thumb, and from six on the second hand starts with it), `jewelbox`
  (ten-frame with gems, stars in the blue family), `path` (princess, or frog in the blue
  family, on square *n* of a 6-square path), and picture-sheet tokens: `pearl` (in shells),
  `yarn` and `bone` (scattered on rugs), `snowflake` (in snow globes), `tower` (linking cubes).
- Layout: `task_style` / `answer_style` = `row`, `col`, `up`, `down`, `dice`, `scatter`. Use
  different styles for task and answer when the answer repeats the task's kind, so the child
  counts instead of matching shapes.
  `size` is the picture size in cm (0.9 for up to 6, 1.25 for up to 3).
- **Picture sheets** (`"picture": "trains"`): one full illustration with 12 numbered badges set
  into the story, answer grid and pattern unchanged. The lane scenes, their task kinds and the
  older scenes for your own sets (`meadow`, `train`, `lagoon`, `ice_gate`, `castle`, `towers`,
  `blocks`, `balloons`, `garden`, `village`) are listed in `references/spec.md`; `"spots"` moves
  the stations (cm in the panel). Each comes after the plain sheet of the same skill as review;
  a picture sheet without one (C14, M7, P1 to P4) comes after the same idea with objects. If the worked example fails after that preparation, do a plain-grid version first (for example a plate with four cookies and one crumb spot, or a plain hat picture with its word). The title
  tells the story beat in one or two lines; the goal names the sheet it follows, if any. Counted
  sets, letters and pictures are plain and uniform in their own containers, decoration stays out
  of the way, and grid sheets stay plain.

Each twelve-task sheet gets a control pattern from a library of 48 symmetric patterns (`"pattern": k` picks
one; index 33 is unused since M1 was dropped; `check` notes a pattern repeated within a set, and no lane repeats one). The tile-back model is in `references/format.md`.

### Order of the original lanes

The numbers lane follows the early-math progression in `presets/numbers/teaching-order.md`
(sources per design choice: `presets/numbers/research.md`): small sets, counting, dice and finger
patterns, comparing, numerals both ways, scattered sets, number path, comparing by counting and
comparing numbers, then ten-frame and one more. Each idea first with real objects, then the
sheet; say what to look for, touch-count and place, then turn the box and fix the wrong tiles
together. One sheet a day across all lanes.

## Fit

Compartment pitch 4.10 cm, rows 3.05 cm and 7.15 cm above the hinge, frames 3.5 cm. If a
user's box does not line up, run `fit-test`, ask for the distance from the centre of the
first to the centre of the sixth compartment (expected 20.5 cm) and adjust `PITCH` in
`scripts/miniluek.py`.
