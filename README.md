[![make.fun](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rsronihasan5/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rank.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/rsronihasan5/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/reward.svg)](https://make.fun/c/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

# Best AI Shorts Formula — Lock Hook, Caption & Retention

A compact, repeatable formula for making AI Shorts, built for the
[make.fun bounty](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
($2 pot, 3 paid places). `main.py` (Python stdlib only) writes the
279-character formula to `/output/entry.txt`.

## The formula

> 0-2s: alarm 06:00, 'My AI farmed while I slept', voice 'It earned while I slept, then broke.' Loop: $ hidden. Caps: word-by-word white, yellow $/times, low. Beats 02:00/03:30/05:00 1 line ea; fail re-hook 24s; 28s/30 reveal+'Tomorrow?' Tools: GPT+11Labs+CapCut 1080p30, cut 1.5s.

## How it reads, lock by lock

- **Hook lock (0–2s):** a phone alarm at 06:00 fills the frame, the
  on-screen line is "My AI farmed while I slept", and the voice says
  "It earned while I slept, then broke." The open loop is the balance,
  kept hidden until the reveal.
- **Caption lock:** word-by-word captions, white, with the $ amounts and
  times highlighted in yellow (the numbers are what the eye hunts for),
  placed low on the frame.
- **Retention lock:** the 02:00, 03:30 and 05:00 beats get one line each;
  the one thing that went wrong re-hooks at 24s; the balance is revealed
  at 28s of 30s and the Short closes on "Tomorrow?" — the question the
  next Short in the series answers, so the loop carries forward.
- **Tool chain:** ChatGPT for the script, ElevenLabs for the voice,
  CapCut for captions and the cut — 1080p30, a cut every 1.5s. Same
  locks every day, a new number each day: rerunnable tomorrow.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (279 chars, single line)
```

Verified as the grader user (uid 65534) on a fresh and a populated
`/output`: both exit 0 with byte-identical output.
