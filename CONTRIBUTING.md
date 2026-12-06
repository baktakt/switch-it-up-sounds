# Adding sounds

Thank you for sharing sounds. The rules are short, and the CI checks most of
them for you.

## 1. The license

Only two licenses are accepted:

| License | Means | What you need to give |
| --- | --- | --- |
| [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Anyone can use the sound for anything, no credit needed | Author and source anyway, as a courtesy |
| [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) | Anyone can use it, as long as the author is credited | Author and source, exactly as the original asks to be credited |

Not accepted: CC-BY-NC (non-commercial), CC-BY-SA (share-alike), the old
freesound "Sampling+" license, "royalty free" packs with their own terms,
and anything sampled from a record, a film or a game. If you are not sure,
leave the sound out.

If you made the sound yourself, write your name as the author and
`original` as the source, and choose CC0 or CC-BY.

## 2. The file

- WAV, **48000 Hz**, 16 or 24-bit PCM, mono or stereo
- at most **20 seconds** and **8 MB**
- trimmed: the sound starts right away and has no long silence at the end
- normalized to a sensible level, without clipping

With ffmpeg: `ffmpeg -i in.flac -ar 48000 -c:a pcm_s16le -map_metadata -1 out.wav`

## 3. The name and the folder

Put it in the folder that fits (see the table in the README) and name it in
lowercase with `a-z`, `0-9`, `-` and `_` only: `sounds/kicks/dusty-808.wav`.
The name is what shows on the pad, so keep it short and descriptive. A new
category needs a change to `tools/build_index.py` and a reason.

## 4. The credits

Add one line to `sounds.csv`:

```
path,license,author,source,notes
sounds/kicks/dusty-808.wav,CC0-1.0,Your Name,https://freesound.org/people/you/sounds/12345/,trimmed
```

`source` is a link to the original page, or `original` if you made it.

## 5. Build and open a pull request

```
python3 tools/build_index.py
```

This checks every file, then rewrites `index.txt` and `CREDITS.md`. Commit
all of it and open a pull request. CI runs the same script with `--check`.

## Removing a sound

If a sound turns out to have the wrong license, open an issue or a pull
request that deletes the file and its line in `sounds.csv`. Copies already
downloaded to a console stay there, but nobody new will get it.
