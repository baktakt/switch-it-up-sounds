# Switch It Up sounds

Free sounds for the pads of [Switch It Up](https://github.com/baktakt/switch-it-up),
the beatmaking studio for the Nintendo Switch.

The app reads this repository directly. Hold a finger on a pad (or press the
right stick in) to open the sound browser, pick a kind of sound, tap a sound
to hear it on the pad and press **keep**. The app downloads the sound to the
SD card the first time you try it, so everything you have used keeps working
offline.

Every sound here is either **CC0** (no conditions at all) or **CC-BY 4.0**
(free to use as long as the author is credited). The author and license of
every sound are in [`CREDITS.md`](CREDITS.md) and in the app's browser.

## What is in here

| Folder | What goes there |
| --- | --- |
| `sounds/kicks` | Bass drums |
| `sounds/snares` | Snares and rimshots |
| `sounds/claps` | Claps and finger snaps |
| `sounds/hats` | Closed, open and pedal hi-hats |
| `sounds/cymbals` | Crashes, rides and splashes |
| `sounds/toms` | Toms |
| `sounds/percussion` | Cowbells, shakers, bells, blips and everything else you hit |
| `sounds/bass` | Bass notes and hits |
| `sounds/tones` | Notes and chords: keys, plucks, pads, guitars |
| `sounds/voices` | Voices, robots and vocal chops |
| `sounds/fx` | Risers, impacts, vinyl, noises |
| `sounds/ambient` | Long textures and drones |
| `sounds/loops` | Whole beats and loops |

The first 175 sounds come from the CC0 sample collection of
[Sonic Pi](https://github.com/sonic-pi-net/sonic-pi/tree/main/etc/samples),
most of them originally from [freesound.org](https://freesound.org). Every
line in `CREDITS.md` links to the original recording.

## Files the app reads

- **`index.txt`**: one line per sound, written by `tools/build_index.py`. The
  app downloads it to know what exists. Do not edit it by hand.
- **`sounds/<category>/<name>.wav`**: the sounds themselves, fetched one by
  one when somebody picks them.

Format of `index.txt` (tab separated, lines that start with anything other
than `sound` are ignored, so new fields can be added at the end):

```
switch-it-up sounds 1
sound	sounds/kicks/808.wav	53782	560	EKVelika	CC0-1.0
      	path                 	bytes	ms 	author  	license
```

## Using your own fork

The app downloads from `https://raw.githubusercontent.com/baktakt/switch-it-up-sounds/main/`.
To use another collection, put its address in a file called `sound-source.txt` in
`/switch/switch-it-up/` on the SD card, for example:

```
https://raw.githubusercontent.com/you/your-sounds/main/
```

To check a fork before you put it on a console, build the desktop version of
the app and run its `siu-sounds` tool. It downloads the list and the sounds
you name exactly the way the app does, and says what is wrong when one fails.

## Adding sounds

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: 48 kHz WAV, a line in
`sounds.csv` with license, author and source, then run
`python3 tools/build_index.py`.

## License

Each sound keeps the license listed for it in `sounds.csv` and `CREDITS.md`
(CC0-1.0 or CC-BY-4.0). The scripts in `tools/` and the documentation are
CC0 as well. See [LICENSE.md](LICENSE.md).
