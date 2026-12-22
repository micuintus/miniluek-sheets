# Format, geometry and the tile-back model

## Preschool mode

Preschool booklets (26.0 × 14.0 cm) are used turned sideways: the upper page holds 12 numbered
tasks, the open box's clear lid lies on the lower page. The child places tile *n* in the
compartment that shows the answer to task *n*, closes the box, turns it over, opens it and
compares the tile backs with the printed pattern. School booklets (23.5 × 15.5 cm) work
differently: the box lies next to the booklet and the answers carry field numbers. This skill
only makes preschool-mode sheets.

## Geometry used

| | |
|---|---|
| Page | A4 landscape, 300 dpi raster PDF |
| Answer grid | 2 rows × 6 columns, pitch 4.10 cm, frames 3.5 cm, centred horizontally |
| Rows | centres 3.05 cm and 7.15 cm above the lower paper edge (= hinge) |
| Plain tasks | 3.4 cm cells at the same column positions, rows at 18.7 cm and 15.15 cm |
| Picture Atlas | Twelve clues across 28.3 cm, twelve answer frames without tile numbers |
| Moon’s lost lullaby | Six clues in a 25 × 9.4 cm picture, six horizontal answer pairs in the same lid grid |
| Box | sold as "26 × 13 cm" closed by dealers; tiles 4 × 4 cm |

The pitch was measured from published booklet pages and confirmed on a physical box.

## Tile backs

Each tile back is blue, red or green with a cream right triangle in one corner (full vertical
side, horizontal leg half the tile width). Seen in the base after closing, turning over and
reopening (base towards the child):

| Tile | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Colour | G | B | R | G | R | B | G | B | R | G | R | B |
| Cream corner | BL | BL | BR | BR | TR | BR | TR | TL | BL | TL | TL | TR |

A tile placed in the lid row far from the hinge lands in the base row away from the hinge,
same column. The printed pattern shows the opened base with the hinge at the top. A box
turned over sideways ends with the hinge near the child, and the pattern stands on its head.
24 of the 40 Atlas patterns and 26 of the 48 in the library look different that way round:
turn the box until the hinge is at the top. Each pattern uses every tile back exactly once,
which fixes the placement: `placement_of(pattern)` in `scripts/luek_model.py`.

## Twelve turns in the Picture Atlas

`atlas_book.layout` assigns a distinct pattern to each of the 40 pages. The Atlas uses 37 entries of
`pattern_library()` and three more arrangements from `block_pattern`. The circle and square
distinguish two sets of six when a clue or answer repeats in either language, or when choosing among
twelve would be a second task. The other pages use one set of twelve. A grey hinge above each pattern
marks its top. A numeral in a frame is a possible answer, not an address. The child can pause between
pictures without filling the other compartments.

Paper tiles need no box: `atlas_extras.paper_back` gives what a tile shows once it is flipped over its upper
edge and stays in its place. `check_paper` compares that with the printed pattern on every page.

## Six turns on the same box

Nia's `moon_book.layout` builds the lower row by reflecting the upper tile backs vertically.
For sheet 01 the upper row is `1 12 | 7 2 | 3 9` and the lower row is `10 6 | 4 8 | 5 11`.
Tile 3 mirrors to 5. The lower pairs carry the child badges 6, 4, 5.

Both compartments in a pair show the same badge and the same crescent number. Place the child
tile on the chosen picture and the crescent tile on the other. In four pairs a wrong choice
swaps green and blue. Both tiles in each of the other two pairs are red. Check the cream
corners as well as the colours.
`moon.py --check` tries all 64 choices of sides per page and printing. Only one arrangement
reproduces the entire pattern.
