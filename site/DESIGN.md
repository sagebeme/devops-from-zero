# The painted wall: how the website looks, and why

**The idea:** Kenyan dukas are painted by hand, walls and all, in one loud colour with big letters. This site is that wall. On it is the plan of the shop's servers, and the plan **grows with the phases**: one box after Phase 1, a shop that rebuilds itself after Phase 8. No other course could use this picture, because it's *this* shop.

## Rules

- **One wall.** The green field is the top of each page, flat, with a skirting line in marigold where it meets the ground. Everything below is quiet paper.
- **The plan is the picture.** It's real text in an SVG, so it can be read, searched and translated. Every part has the name it has in the lessons. New parts of the chosen phase are marigold, older ones are plain, and later ones are a faint sketch without words. It opens on the phase you're in, so a newcomer meets one server and not twelve boxes.
- **Marigold marks one thing at a time**: what's new in the plan, the way on (the one button), a finished day. It never carries the meaning alone.
- **One typeface**, Archivo: narrow and heavy for painted headings, normal for reading. IBM Plex Mono only for real commands, file names and output.
- **No cards, shadows, gradients, pills or icons.** Lines and space do the work. Corners are square.
- **No invented numbers.** The days, files and servers come from `assets/course.js`, which is made from the lessons.

## The days

Seventy rows at once is a wall of the wrong kind. The phase you're in is open and the others are folded to one line: name, days, how many are done.

## Copying commands

Each command has its own Copy button, and its comment stays behind. There's never one button for a list of commands: some are for the laptop and the next is for the server. Scripts and settings files have one button for the whole. Output has none.

## Colours

| Name | Light | Dark | For |
|---|---|---|---|
| wall | `#0B5A43` | `#0A3F30` | the painted field |
| on-wall | `#F2F7F1` | `#E7F0EA` | text and lines on it (8.1 and 11.0 to 1) |
| marigold | `#FFC02E` | `#FFC02E` | what's new, the button, a finished day |
| ground | `#F3F6F2` | `#101714` | the page |
| ground-2 | `#E4EBE4` | `#18221D` | code, every second phase |
| ink | `#14231C` | `#E2EAE4` | text |
| ink-2 | `#4A5C52` | `#9DB0A5` | notes |
| line | `#C3CFC6` | `#2E3D35` | rules |
| link | `#07684A` | `#6FD0A8` | links, focus |

## Movement

When you choose another phase, its parts of the plan appear (200 ms). Nothing else moves, and nothing at all with `prefers-reduced-motion`.

## Widths

From 900 px the lesson has a margin column: what's on the page, your files, the commands and the button. It has to fit in 800 px of height, so five files or more start folded. Below that it's one column, and the plan scrolls sideways inside its frame rather than shrinking until nobody can read it.
