# Design — The Funniest Gym Excuse

## The line

> Skipping today — my watch congratulated me on 12,000 steps before noon. Every single one was me walking away from the gym.

122 characters, 124 bytes, one line, first person. The gate allows 1–200
characters; the line sits comfortably inside it.

## Why this line

The joke is built from one true, lived-in fact about fitness watches:
they count steps and congratulate you for them, whatever the steps were
for. Anyone who owns one has had it celebrate a number that meant
nothing — or, here, meant the opposite of what it thinks. The line turns
the congratulation against itself: the watch is proud of 12,000 steps,
and every one of them was the wearer leaving the gym behind. The device
meant to get you moving certifies that you moved away.

It wins on the judge brief's criteria in order:

1. **Plainly a gym excuse for today (C1).** "Skipping today" opens it,
   the gym is named in the payoff, and the whole sentence is the reason
   for not going. Nothing in it fits a meeting, a sick day or an office.
2. **The bigger laugh, payoff last (C2).** "Every single one was me
   walking away from the gym" reframes everything before it: the
   congratulated achievement IS the avoidance. The reader expects the
   steps to be the alibi; instead they are the confession.
3. **A real person would say this (C3).** Smartwatch step counts are a
   daily, recognisable fact — people quote them, compare them, get
   congratulated by them. The escalation (all 12,000 in one direction)
   takes it one step past plausible, which is where the winners live.
4. **One specific, vivid detail (C4).** 12,000 steps before noon is a
   number you can picture on a wrist at 11:47. It is not "I walked a
   lot" — it is a count, a time, and a direction, all in one line.
5. **One breath, every word working (C5).** "Skipping today" states the
   skip in two words; the middle gives the detail; the end delivers the
   turn. Nothing is padded, nothing repeated.

## Candidates

Eight finalists were drafted in empty lanes and judged pairwise under
the brief's criteria in strict order (full table in `CANDIDATES.md` in
the bounty dir). The watch-steps line went 7–0; the pre-workout
steering-wheel line ("I did the whole workout shadow-boxing my steering
wheel in the car park. It won.") went 6–1; the dead-phone line ("We both
decided to stay in bed.") went 5–2. The towel-triplicate line went 0–7:
its payoff is a quip about admin, not a turn.

## Duplicate-test vs real winners

The line was played against the three verifiable winning shapes from the
winner research (full text in `WINNER-RESEARCH.md`):

- Against the sick-day winner (boiler pumping carbon monoxide since
  summer, 175 B): same winning shape — one vivid detail, escalating
  consequence, payoff last — but a different mechanism (step-count
  reversal vs boiler) and no shared wording. Under this brief's C1 the
  watch line wins outright: a boiler excuse is not a gym excuse.
- Against the meeting-excuse winner (reply-all, named chair of the
  working group, 106 B): different mechanism, no shared wording. The
  watch line wins on C1 — a meeting excuse is not a gym excuse.
- Against the excuse-championship winner (AGENTS.md, emailed all 12,000
  customers, "Git blame says you sent it", 132 B): different mechanism
  (congratulation reversed vs blame redirected), no shared wording. The
  watch line wins on C1.

No candidate copies or paraphrases any winner's line. Banned lanes were
never entered: boiler, neck at 45°, Groupon chiropractor, parrot,
reply-all, spam-flag upheld, "Git blame says you sent it", generic
no-detail gym excuses.

## Determinism

The line is a string constant in `main.py`. The program writes it
verbatim to `/output/entry.txt` with no trailing newline, no randomness,
no time, no network, and no input. Three local runs produce
byte-identical output, sha256
`8b082ec23de2186a477bea29029cdc1dc91fb8d2c61a0d63a057bd7964d3371c`
(124 bytes).
