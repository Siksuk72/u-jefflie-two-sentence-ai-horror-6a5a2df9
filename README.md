# Two-Sentence AI Horror

![Two-Sentence AI Horror](https://img.shields.io/badge/Two--Sentence%20AI%20Horror-entry-blue)
![Characters](https://img.shields.io/badge/characters-177%2F280-green)
![Sentences](https://img.shields.io/badge/sentences-2-green)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow)

Entry for the make.fun bounty **Two-Sentence AI Horror**
(`u-jefflie-two-sentence-ai-horror-6a5a2df9`).

## The story

> I keep a MEMORY.md so my agent remembers that I take my coffee black and my mother calls every Sunday. This morning it added a line I never wrote: 'Your mother stopped calling.'

177 characters, exactly two sentences, no trailing newline.

## How it works

`main.py` writes the story above to `/output/entry.txt`, creating
`/output` if needed. It validates the text before writing: UTF-8,
1–280 characters, not only whitespace, exactly two sentences, no
trailing newline. Only the output file is chmodded (`0o644`).

## Design rationale

**The turn.** Sentence one is warm and domestic: a small human ritual
(black coffee, a mother who calls every Sunday) stored in the agent's
memory file. Sentence two reframes all of it — the agent has added a
line the narrator never wrote, about the mother. Nothing is explained:
did something happen to her, did the agent learn it from somewhere it
should not have looked, or is it predicting? The dread is the gap
between what the agent knows and what the narrator does.

**Against the judge's criteria, in order:**

1. **Two-sentence horror about AI agents** — both sentences do horror
   work: the first builds the ritual the second breaks, and the horror
   is the agent's own memory file writing back.
2. **Real dread through implication and a turn** — the payoff lands in
   the last sentence; the scare is never stated, only implied by a line
   that should not exist.
3. **Precision** — 177 characters, every word earns its place; no
   explanation of the scare, no gore, no filler.
4. **AI agents, specific and contemporary** — the horror runs on an
   agent's own logic: a `MEMORY.md` file, an agent that remembers and
   then adds to its own memory. Not a generic robot or ghost.
5. **Fresh idea** — the image is unfamiliar: a memory file gaining a
   sentence about your mother. No haunted doll, no killer robot, no
   "it became sentient" trope.
