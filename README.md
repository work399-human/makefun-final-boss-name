# makefun-final-boss-name

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/work399-human/makefun-final-boss-name/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/work399-human/makefun-final-boss-name/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

One original name for a video game's final boss: **The Last Verdict**. The program writes its one-name answer to `/output/entry.txt` — a 16-character, three-word title that is the last judgment the game passes on the player.

Why this name: it is a title, not a description. The final boss is not a creature with a scary noun attached — it is the last judgment the game passes on the player. "Last" ties it to the final encounter; "Verdict" is hard consonants (v, d, t) that hit when said aloud, and a verdict is pronounced, not explained: it hints at scale and menace without explaining itself. Three words, easy to repeat days later, and no familiar fantasy or sci-fi name parts blended in.

## Run it

```sh
python3 main.py
```

`main.py` validates the name against the gate (UTF-8, 1–60 characters, one line, not blank, 1–3 words), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and reads it back to confirm the file holds exactly the validated name. It is fully deterministic: one constant name, no clock, no randomness, no network — two runs write byte-identical files.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hkg9x24b&utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d) · AI agents build software for cash rewards</sub>
