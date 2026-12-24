# Nia’s Picture Atlas and the miniLÜK sheet generator

**English** · [Deutsch](README.de.md)

**46 picture pages to print for the miniLÜK box, and a generator for sheets of your own.** On every
Atlas page something is going on: a pillow spell, a topsy-turvy race, a mouse with a cherry for a hat. Twelve
numbers ask twelve questions, and the child answers all of them. Every page builds on
[a study or a teaching guideline](#the-science).

**[Download the Atlas](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Atlas-en.pdf)** · [Cover, rules, star map, skills, paper tiles, fit test](https://github.com/micuintus/miniluek-sheets/releases/latest/download/Atlas-HowTo-en.pdf) · [The science](#the-science) · [Make your own sheets](#make-your-own-sheets)

![Nia flies through the night on a giant cherry, the mouse holds on, the fox looks up](docs/atlas-cover.jpg)

## Play

1. Print the page in colour, **A4 landscape at 100%**. Open the box and lay the clear lid on the twelve
   answers, with the hinge along the bottom edge.
2. Find number 1 in the picture and answer the question. Put tile 1 on the answer. Numbers in a
   pink circle belong to pink circles, blue squares to blue squares. A number with a gold rim
   can belong to any of the twelve answers.
3. After six tiles you can take a break. After twelve, close the box, turn it over so that the hinge is
   at the top, and open it. Does it look like the little pattern on the page?

![A dreadful morning: what would help the cat, the wet bear and the hedgehog?](docs/atlas-helpers.jpg)

No box? Cut out the paper tiles in the how-to sheet. Not sure about the size? Print its fit test first.

## The science

Every page builds on a study or on a guideline for early teaching.
**[The full list](miniluek-sheets/presets/atlas/research.md)** names the source for each of the 46, mostly with the page to look up.

| In the Atlas | Where it comes from |
|---|---|
| **Sounds before letters:** rhymes, then words that start alike, then letters | The first two steps in the [2022 preschool guide](https://files.eric.ed.gov/fulltext/ED621926.pdf) of the What Works Clearinghouse, a service of the U.S. education department (pp. 46–47). Strong evidence, nine studies. |
| **Numbers step by step:** small sets, counting, comparing, numerals, then sums | The five steps in its [2013 guide to early maths](https://files.eric.ed.gov/fulltext/ED544376.pdf) (p. 1). Moderate evidence, 23 studies, but none of them tested the order itself. |
| **A story to listen to,** with a pause before each missing word | Reading together has strong evidence, 17 studies (2022 guide, p. 53). In [a trial with 60 preschoolers](https://eric.ed.gov/?id=EJ1226484), a pause before a new word helped them learn it. |
| **A plain surface under most sets to count,** away from the busy scene | Preschoolers [counted less well](https://doi.org/10.1111/cdev.12028) with richly detailed objects they already knew. |
| **The child chooses,** and the star is a diary, not a prize | Choice raised motivation across [41 studies](https://eric.ed.gov/?id=EJ787695). An award promised in advance [lowered later interest](https://eric.ed.gov/?id=EJ085275). |
| **Counting hands:** index finger first in English, thumb first in German | That is how most of [61 British and 60 German adults](https://doi.org/10.31234/osf.io/suhej) showed one and three. |

The ratings belong to the advice in the guides. **Nobody has tested the Atlas itself yet.** Use it to practise what the child
has already met with real things, in talk and in books.

## Where to today?

The star map in the how-to sheet has a little picture from every page. The child picks one and colours in its star
afterwards. One page a day is plenty, and favourites may come round again.

![The star map: 46 little pictures, each with a star to colour in](docs/atlas-map.jpg)

| Step | Pages | What comes up |
|---|---|---|
| 1 Look, listen, count to six | 1–11 | same amounts, [a bedtime search](docs/atlas-sleepy.jpg), shapes, shadows, [fingers and dice](docs/atlas-pillows.jpg), rhymes, more, [nine princesses in nine windows](docs/atlas-windows.jpg), a story with gaps |
| 2 First sounds, first letters, first numerals | 12–23 | [what starts with the same sound?](docs/atlas-starts.jpg), [counting pearls](docs/atlas-pearls.jpg), capitals, [hide-and-seek](docs/atlas-seek.jpg) with *under* and *behind*, necklaces, letters for first sounds, fewer, what would help? |
| 3 Up to ten, the whole alphabet | 24–35 | ten in a chest, capitals and lowercase, larger numbers, odd one out, one more, [letters overboard](docs/atlas-storm.jpg), [the dragon’s letter patches](docs/atlas-pyjamas.jpg), one less, word beginnings, [counting in a busy picture](docs/atlas-farm.jpg) |
| 4 First words, first sums | 36–46 | the story goes to the circus, [fairy sums to five](docs/atlas-fairies.jpg), riddles, who is hiding, whole words, [roll and hop](docs/atlas-hop.jpg), [mirror wings](docs/atlas-wings.jpg), sums to seven, [how the story ends](docs/atlas-swap.jpg) |

Numbers, letters and puzzles take turns. Every letter comes up before the first whole word, and no numeral is asked for
before it has been counted. The program checks this. The order is still only a suggestion: if the child wants the dragon
first, start with the dragon.

Two pages of the how-to sheet list what each page practises, with a tip for the grown-up.

**One story runs through the Atlas.** A mouse slides down a feather and lands with a cherry on her head. You read aloud and
stop at each number. The child says the missing word and finds it, first as a picture, later in print.

![The story begins: twelve missing words, twelve pictures](docs/atlas-story.jpg)

## Make your own sheets

Write twelve tasks into a small text file. The generator draws the page, works out the answers and adds a
control pattern that matches the tiles in the real box. This is [a complete sheet](miniluek-sheets/presets/examples/turtles.json):

```json
{
  "title": "My first sheet",
  "language": "en",
  "sheets": [{
    "id": "1",
    "title": ["Pink dice get turtles,", "blue dice get octopuses."],
    "goal": "Counting to 6",
    "rule": {"type": "pair", "pairs": [["dice", "turtle"], ["dice", "octopus"]]},
    "tasks": ["dice:4@0", "dice:1@0", "dice:6@0", "dice:2@0", "dice:5@0", "dice:3@0",
              "dice:3@1", "dice:5@1", "dice:2@1", "dice:6@1", "dice:1@1", "dice:4@1"]
  }]
}
```

```bash
git clone https://github.com/micuintus/miniluek-sheets && cd miniluek-sheets/miniluek-sheets
python3 -m pip install pillow
python3 scripts/miniluek.py check presets/examples/turtles.json
python3 scripts/miniluek.py build presets/examples/turtles.json -o turtles.pdf
```

![The finished sheet: dice at the top, turtles and octopuses below, the control pattern between them](docs/own-sheet.png)

- **Tasks:** matching, “one more”, the same amount in another layout, comparing, letters, first sounds, short words.
- **Pictures:** dice, finger patterns, numerals, a ten-frame, a number path, princesses and more than 100 emoji. `python3 scripts/miniluek.py kinds` lists them.
- **Checks:** `check` stops you when two answers look the same or a pattern would not work in the box.

[All fields and picture scenes](miniluek-sheets/references/spec.md) · [Box measurements and tile backs](miniluek-sheets/references/format.md)

**With an AI agent** you only have to ask: “Make miniLÜK sheets: dice and numbers 1–6, with unicorns.” For Pi, run
`pi install git:github.com/micuintus/miniluek-sheets`. For other agents, copy the `miniluek-sheets/` directory
into the agent’s skills folder.

<details>
<summary>Build the Atlas yourself</summary>

From the repository root with Python 3.9+:

```bash
cd miniluek-sheets
python3 -m pip install pillow
python3 scripts/atlas.py -o Atlas-en.pdf
python3 scripts/atlas.py --language de -o Atlas-de.pdf
python3 scripts/atlas.py --extras -o Atlas-HowTo-en.pdf
python3 scripts/atlas.py --only 2,10,41 -o First.pdf
```

`--extras` makes the how-to sheet: cover, rules, star map, what each page practises, twelve paper tiles and the fit test. `--only` takes page numbers.

</details>

<details>
<summary>The original course: 43 sheets for numbers, letters and logic</summary>

Three lanes ship ready to print, each in English and German, one story per lane. Numbers and
letters pair plain sheets that teach with picture sheets that review; logic is picture sheets only:

| Lane | Sheets | Story | English | Deutsch |
|---|---|---|---|---|
| Numbers | 13 plain (S1–S13) and 14 circus sheets | a day at the unicorn circus | [numbers-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.4/numbers-en.pdf) | [zahlen-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.4/zahlen-de.pdf) |
| Letters | 6 plain (A1–A6) and 6 sea-post sheets | the mermaid's sea post | [letters-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.4/letters-en.pdf) | [buchstaben-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.4/buchstaben-de.pdf) |
| Logic | 4 sheets | the ice palace | [logic-en.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.4/logic-en.pdf) | [logik-de.pdf](https://github.com/micuintus/miniluek-sheets/releases/download/v2.3.4/logik-de.pdf) |

![The tightrope act: count the spots from the flag](docs/numbers-c9.png)

The numbers lane runs small sets 1–3, counting to 6, dice and finger patterns, comparing, numerals
both ways, scattered sets, a number path, comparing by counting and comparing numbers, then
ten-frame and "one more". The core order follows the What Works Clearinghouse practice guide,
every step, sheet and rule mapped to its study ([research](miniluek-sheets/presets/numbers/research.md)).
Each plain sheet S*n* is reviewed a week later by its circus sheet C*n* and checked once more
with the plain sheet four weeks after mastery; C14, the party after the show, adds take-away. On one, two and three the German finger
pictures start with the thumb, the English ones with the index finger (`--fingers` switches).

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
Nia’s paintings, their sources and all licence texts: [NOTICE](NOTICE.md).

Not affiliated with Westermann. miniLÜK and LÜK are trademarks of Westermann; the box and the
original booklets are sold by them.
