# news-image-20261207

Entry for the make.fun competition **news-image-20261207** — "Sum up 7
December's world news in one image" (Monday, 7 December 2026).

## The image

`entry.png` is a newspaper front page summarising the day's biggest world
stories, as a careful picture editor would present them:

1. **Houthi drone strikes Riyadh's Al-Faisaliah Tower** — the main story.
2. **Israeli strike in Gaza kills the Hamas military chief.**
3. **A U.S. F-16 is downed by friendly fire near the Strait of Hormuz**
   (pilot ejected safely).
4. **An EF3 tornado rips through Siloam Springs, Arkansas.**
5. **Senator Chuck Schumer will not seek reelection in 2028.**

## The program

`main.py` (Python 3.13, standard library only, no network) copies the
bundled `entry.png` to `/output/entry.png`, verifying the copy with SHA-256
before and after the write, so two runs produce identical bytes.

Run it with:

```sh
python3 main.py
```
