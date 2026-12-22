# Nia’s Picture Atlas

**Forty picture pages for the miniLÜK box, in English and German.** On every page something is
going on: a pillow spell, a topsy-turvy race, hide-and-seek at Grandma’s. Twelve numbers in the
picture ask twelve questions. The child answers all of them, one tile at a time.

![A dreadful morning: what would help the cat, the wet bear and the hedgehog?](docs/atlas-helpers.jpg)

## Play

1. Print the page in colour, **A4 landscape at 100%**. Open the box and lay the clear lid on the twelve
   answers, with the hinge along the bottom edge.
2. Find number 1 in the picture and answer the question. Put tile 1 on the answer. Numbers in a
   pink circle belong to pink circles, blue squares to blue squares. A number with a gold rim
   can belong to any of the twelve answers.
3. After six tiles you can take a break. After twelve, close the box, turn it over so that the hinge is
   at the top, and open it. Does it look like the little pattern on the page?

## Download

| | English | Deutsch |
|---|---|---|
| **Picture Atlas**, 40 pages | [Atlas-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Atlas-en.pdf) | [Atlas-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Atlas-de.pdf) |
| **How to play**, paper tiles, fit test | [Atlas-HowTo-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Atlas-HowTo-en.pdf) | [Atlas-HowTo-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Atlas-HowTo-de.pdf) |
| Two-player book: **the moon’s lost lullaby**, 16 pages | [Lullaby-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Lullaby-en.pdf) | [Lullaby-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Lullaby-de.pdf) |
| Its chooser and rules | [Lullaby-Start-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Lullaby-Start-en.pdf) | [Lullaby-Start-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Lullaby-Start-de.pdf) |
| Its read-aloud pages | [Lullaby-Stories-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Lullaby-Stories-en.pdf) | [Lullaby-Stories-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Lullaby-Stories-de.pdf) |
| Two-player book: **the Flying Hat**, 16 pages | [Flying-Hat-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Flying-Hat-en.pdf) | [Flying-Hat-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Flying-Hat-de.pdf) |

No box? Cut out the paper tiles in the how-to sheet. Not sure about the size? Print its fit test first.

## Forty pages in four steps

| Step | Pages | What comes up |
|---|---|---|
| 1 Look, listen, count to six | 1–10 | same amounts, [a bedtime search](docs/atlas-sleepy.jpg), shapes, nine windows, [fingers and dice](docs/atlas-pillows.jpg), rhymes, more, shadows |
| 2 First numerals, first letters | 11–20 | capitals, [counting pearls](docs/atlas-pearls.jpg), [hide-and-seek](docs/atlas-seek.jpg) with *under* and *behind*, first sounds, necklaces, fewer, what would help? |
| 3 Up to ten, both cases | 21–30 | [counting in a busy picture](docs/atlas-farm.jpg), vowels, larger numbers, odd one out, one more, one less, ten in a chest |
| 4 First sums, first words | 31–40 | [fairy sums to five](docs/atlas-fairies.jpg), word beginnings, who is hiding, riddles, [roll and hop](docs/atlas-hop.jpg), whole words, [mirror wings](docs/atlas-wings.jpg), sums to seven |

![All forty pages](docs/atlas-overview.jpg)

Numbers, letters and puzzles take turns. One page a day is plenty. The order is a suggestion:
if the child wants the dragon first, start with the dragon.

[What each page practises, what to try away from it, and the research](miniluek-sheets/presets/atlas/research.md).

## Make the Atlas

From the repository root with Python 3.9+:

```bash
cd miniluek-sheets
python3 -m pip install pillow
python3 scripts/atlas.py -o Atlas-en.pdf
python3 scripts/atlas.py --language de -o Atlas-de.pdf
python3 scripts/atlas.py --extras -o Atlas-HowTo-en.pdf
python3 scripts/atlas.py --only 2,15,35 -o First.pdf
```

`--extras` makes the how-to sheet: how to play, twelve paper tiles and the fit test. `--only` takes page numbers.

## Two-player companion: Nia and the moon’s lost lullaby

**16 picture stories for the miniLÜK box, in English and German.** The moon has forgotten
his lullaby. Pick a picture from the [storybook cover](docs/nia-chooser.jpg) and catch a sound
for him.

![The feather slide: the child supplies six missing words while the adult reads](docs/nia-feather.jpg)

Read up to the first number: “The …” Find the animal wearing the hat. Is the word *fox* or
*fog*? The child puts tile 1 on the word they choose. You play the moon. Put tile 12, the
number beside the crescent, on the remaining word. Read on.

### Play one page of the lullaby

Print **A4 landscape at 100%**. Lay the clear lid on the answers, hinge along the bottom edge.
The child gets tiles 1–6. Each clue has two neighbouring choices with its number. On each turn
you cover the other picture with the indicated moon tile, even after a wrong choice. After six
turns the box is full. Close, turn over with the hinge at the top and open. Compare the colours
**and the pale corners**.

- **First game:** patch the dragon’s pyjamas (01) or rescue the blueberries (02).
- **Reading:** finish the fox’s story (10) or deliver a wish at the [dream tree](docs/nia-tree.jpg)
  (14). The optional read-aloud PDF shows what happens next.
- **Logic:** match a pair of stitches (12) before continuing a chain (12b). The nine windows
  in the ice palace (13) ask a different question: where is the princess?
- **Addition:** one more marshmallow (11), spots on two wings (15), then sums on bells (16).

[What to try first, where a shortcut works and the evidence for each story](miniluek-sheets/presets/moon/research.md).

## Nia and the Flying Hat

What happens to the cherry after *The Feather Slide*? The [second book](docs/flying-hat.jpg)
opens with that scene and continues through five new adventures. Each chapter has six
missing words. Turn the sheet over to read the completed story and see the surprise.
There’s a place at the end for the child to draw Nia a hat.

Print all 16 pages in order on eight loose A4 sheets, landscape, actual size, double-sided
with **short-edge binding**. Keep the inside cover (page 2) beside the box. Here the adult
lays out the moon tiles once per chapter: **12, 7, 9, 8, 11, 10**. Only the child’s numbers
appear in the word boxes. This order belongs to *The Flying Hat*, not the first book.

[How to read together and what the evidence supports](miniluek-sheets/presets/flying-hat/research.md).

## Make the two-player books

From a checkout, with Python 3.9+:

```bash
cd miniluek-sheets
python3 -m pip install pillow
python3 scripts/moon.py --guide -o Start-en.pdf
python3 scripts/moon.py -o Nia-en.pdf
python3 scripts/moon.py --stories -o Stories-en.pdf
python3 scripts/moon.py --language de -o Nia-de.pdf
python3 scripts/moon.py --only 7,9 --again -o Encore.pdf
python3 scripts/flying_hat.py -o Flying-Hat-en.pdf
python3 scripts/flying_hat.py --language de -o Flying-Hat-de.pdf
```

For `moon.py`, use `--language de` on the guide and stories too. `--only` takes page numbers in play order.
`--again` makes the b sheets with different answers or clues and a different pattern.
Ten have another illustration. `--fit` adds a fit test and `--key` appends the solutions.

The read-aloud PDF goes with 10 (pages 1–2), 14 (3–4) and 14b (5–6). Save the second
page of each pair for the end.

### Play the music

For [Peter and the Wolf](docs/nia-peter.png), a circle is a knee tap and a triangle is a clap.
Three chimes count you in. Echo each character’s three beats in the quiet bar. This is
an original waltz, not the orchestral score.

```bash
python3 -m pip install numpy
python3 scripts/music_box.py -o 07-Waltz.wav
python3 scripts/music_box.py --again -o 07b-Waltz.wav
```

### Agent skill

For Pi: `pi install git:github.com/micuintus/miniluek-sheets`. For other agents, copy the
`miniluek-sheets/` directory into the agent’s skills folder. [Box measurements and tile backs](miniluek-sheets/references/format.md).

<details>
<summary>Original twelve-task course: 43 sheets, downloads and custom sets</summary>

Three lanes ship ready to print, each in English and German, one story per lane. Numbers and
letters pair plain sheets that teach with picture sheets that review; logic is picture sheets only:

| Lane | Sheets | Story | English | Deutsch |
|---|---|---|---|---|
| Numbers | 13 plain (S1–S13) and 14 circus sheets | a day at the unicorn circus | [numbers-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.3/numbers-en.pdf) | [zahlen-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.3/zahlen-de.pdf) |
| Letters | 6 plain (A1–A6) and 6 sea-post sheets | the mermaid's sea post | [letters-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.3/letters-en.pdf) | [buchstaben-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.3/buchstaben-de.pdf) |
| Logic | 4 sheets | the ice palace | [logic-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.3/logic-en.pdf) | [logik-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.3/logik-de.pdf) |

![The tightrope act: count the spots from the flag](docs/numbers-c9.png)

The numbers lane runs small sets 1–3, counting to 6, dice and finger patterns, comparing, numerals
both ways, scattered sets, a number path, comparing by counting and comparing numbers, then
ten-frame and "one more". The core order follows the What Works Clearinghouse practice guide,
every step, sheet and rule mapped to its study ([research](miniluek-sheets/presets/numbers/research.md)).
Each plain sheet S*n* is reviewed a week later by its circus sheet C*n* and checked once more
with the plain sheet four weeks after mastery; C14, the party after the show, adds take-away. The German finger pictures count from the thumb, the English ones from
the index finger (`--fingers` switches).

The letters lane teaches letters, first sounds, word beginnings and short printed words; M2 reviews A2
the other way round, M3–M6 review A3–A6 with new words, and M7 reads words in the reverse direction. A1
has no sea-post revisit. It
borrows the literacy-precursor evidence without the numbers lane's tight mapping
([research](miniluek-sheets/presets/letters/research.md)). Until the number sheets are
mastered, they keep five days a week and a letters or logic sheet takes the other two, so one
sheet a day stays the cap.

The logic lane has four sheets with no plain sheet before them: AB patterns, the same shape in
another colour and size, odd one out, the same place on a map. Each comes after the same idea
with objects ([research](miniluek-sheets/presets/logic/research.md)).

Each lane sheet runs one direction, no answer is a copy of another task (on one-more sheets the equal set is the intended lure), pink and blue families halve
the search on the two-pair sheets, and every page prints its sheet id at the lower left.

| | |
|---|---|
| ![Who has more dots?](docs/numbers-s5.png) | ![Bottle post: which picture starts with the letter?](docs/letters-m3.png) |
| ![Necklaces: which charm comes next?](docs/logic-p1.png) | |

### Generate the original sets

```bash
python3 scripts/miniluek.py build presets/numbers/numbers.json -o numbers.pdf
python3 scripts/miniluek.py build presets/numbers/zahlen.json -o zahlen.pdf
python3 scripts/miniluek.py build presets/letters/letters.json -o letters.pdf
python3 scripts/miniluek.py build presets/logic/logic.json -o logic.pdf
python3 scripts/miniluek.py fit-test -o fit.pdf          # --language de for German labels
```

Print landscape at **100 % / actual size**. Open the box and lay the clear lid on the sheet with
the hinge on the lower paper edge: every picture sits in one compartment. Tile 1 goes on the
answer to task 1, and so on. Close the box, turn it over so that the hinge is at the top, open it
and compare with the printed pattern.

Or ask your agent: "make miniLÜK sheets: dice and numbers 1–6, with unicorns".

### Your own sets

Copy a preset, edit titles and tasks, then `python3 scripts/miniluek.py check your-set.json`.
Matching (one or two colour families), "one more", same-thing and comparing sheets (dots or
numerals) are supported; pictures include drawn
princesses, finger patterns, dice, numerals, a ten-frame, a number path and 109 emoji.
Format and picture scenes: [spec](miniluek-sheets/references/spec.md).

### How it works

- Geometry: compartment pitch 4.10 cm, measured and checked on a real box.
- Control patterns: the twelve tile backs (three colours, a cream triangle in one of four
  corners) were mapped from published example exercises and checked on the box. Every pattern
  in the library uses each tile once and is symmetric. Details: [format](miniluek-sheets/references/format.md).
- Order and sources per lane: `teaching-order.md` and `research.md` in [numbers](miniluek-sheets/presets/numbers/), [letters](miniluek-sheets/presets/letters/) and [logic](miniluek-sheets/presets/logic/).

</details>

## Credits and licences

Code and the drawn princesses and hands: MIT ([LICENSE](LICENSE)). Emoji: Noto Emoji by Google,
SIL Open Font License 1.1. Font: Andika by SIL International, SIL Open Font License 1.1.
Nia's illustrated backgrounds, the waltz, sources and licence texts: [NOTICE](NOTICE.md).

Not affiliated with Westermann. miniLÜK and LÜK are trademarks of Westermann; the box and the
original booklets are sold by them.
