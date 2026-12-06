#!/usr/bin/env python3
"""Checks every sound and writes index.txt and CREDITS.md.

    python3 tools/build_index.py           # rewrite index.txt and CREDITS.md
    python3 tools/build_index.py --check   # fail if anything is wrong or out of date (CI)

Only the Python standard library is used.
"""
import csv
import os
import re
import sys
import wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LICENSES = {
    "CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "CC-BY-4.0": "https://creativecommons.org/licenses/by/4.0/",
}
CATEGORIES = ["kicks", "snares", "claps", "hats", "cymbals", "toms", "percussion",
              "bass", "tones", "voices", "fx", "ambient", "loops"]
PATH = re.compile(r"^sounds/([a-z0-9_-]{1,64})/([a-z0-9_-]{1,64})\.wav$")
MAX_BYTES = 8 * 1024 * 1024  # the app refuses larger files
MAX_SECONDS = 20.0           # the app cuts longer sounds


def fail(errors, message):
    errors.append(message)


def read_rows(errors):
    rows = {}
    with open(os.path.join(ROOT, "sounds.csv"), newline="", encoding="utf-8") as handle:
        for number, row in enumerate(csv.DictReader(handle), start=2):
            path = (row.get("path") or "").strip()
            where = f"sounds.csv line {number}"
            if path in rows:
                fail(errors, f"{where}: {path} is listed twice")
                continue
            match = PATH.match(path)
            if not match:
                fail(errors, f"{where}: '{path}' must look like sounds/<category>/<name>.wav, lowercase, a-z 0-9 - _")
                continue
            if match.group(1) not in CATEGORIES:
                fail(errors, f"{where}: unknown category '{match.group(1)}', use one of {', '.join(CATEGORIES)}")
            license_id = (row.get("license") or "").strip()
            if license_id not in LICENSES:
                fail(errors, f"{where}: license '{license_id}' is not accepted, use {' or '.join(LICENSES)}")
            for field in ("author", "source"):
                value = (row.get(field) or "").strip()
                if not value:
                    fail(errors, f"{where}: {field} is missing")
                if "\t" in value or "\n" in value:
                    fail(errors, f"{where}: {field} may not hold tabs or line breaks")
            rows[path] = {k: (v or "").strip() for k, v in row.items()}
    return rows


def check_wav(path, errors):
    full = os.path.join(ROOT, path)
    size = os.path.getsize(full)
    if size > MAX_BYTES:
        fail(errors, f"{path}: {size} bytes, the limit is {MAX_BYTES}")
    try:
        with wave.open(full, "rb") as wav:
            channels, width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
    except (wave.Error, EOFError) as error:
        fail(errors, f"{path}: not a PCM WAV file ({error})")
        return size, 0
    if channels not in (1, 2):
        fail(errors, f"{path}: {channels} channels, use mono or stereo")
    if width not in (2, 3):
        fail(errors, f"{path}: {8 * width}-bit, use 16 or 24-bit PCM")
    if rate != 48000:
        fail(errors, f"{path}: {rate} Hz, use 48000 Hz")
    seconds = frames / rate if rate else 0.0
    if seconds > MAX_SECONDS:
        fail(errors, f"{path}: {seconds:.1f} seconds, the limit is {MAX_SECONDS:.0f}")
    return size, int(round(seconds * 1000))


def main():
    check_only = "--check" in sys.argv[1:]
    errors = []
    rows = read_rows(errors)

    on_disk = set()
    for folder, _, files in os.walk(os.path.join(ROOT, "sounds")):
        for name in files:
            if name.startswith("."):
                continue
            on_disk.add(os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/"))
    for path in sorted(on_disk - set(rows)):
        fail(errors, f"{path}: has no line in sounds.csv")
    for path in sorted(set(rows) - on_disk):
        fail(errors, f"{path}: listed in sounds.csv but the file is missing")

    entries = []
    for path in sorted(set(rows) & on_disk, key=lambda p: (CATEGORIES.index(p.split('/')[1]) if p.split('/')[1] in CATEGORIES else 99, p)):
        size, millis = check_wav(path, errors)
        row = rows[path]
        entries.append((path, size, millis, row["author"], row["license"], row["source"]))

    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} problem(s)")
        return 1

    index = ["switch-it-up sounds 1",
             "# sound<TAB>path<TAB>bytes<TAB>milliseconds<TAB>author<TAB>license. Written by tools/build_index.py."]
    index += ["\t".join(["sound", p, str(s), str(m), a, l]) for p, s, m, a, l, _ in entries]
    index_text = "\n".join(index) + "\n"

    credits = ["# Credits", "",
               "Every sound in this repository, who made it and under which license.",
               "This file is written by `tools/build_index.py` from `sounds.csv`. Do not edit it by hand.", "",
               "| Sound | Author | License | Source |", "| --- | --- | --- | --- |"]
    for p, _, _, a, l, src in entries:
        credits.append(f"| `{p}` | {a} | [{l}]({LICENSES[l]}) | {src} |")
    credits_text = "\n".join(credits) + "\n"

    outputs = {"index.txt": index_text, "CREDITS.md": credits_text}
    stale = []
    for name, text in outputs.items():
        target = os.path.join(ROOT, name)
        current = open(target, encoding="utf-8").read() if os.path.exists(target) else None
        if current == text:
            continue
        if check_only:
            stale.append(name)
        else:
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
    if stale:
        print(f"{', '.join(stale)} out of date: run python3 tools/build_index.py and commit the result")
        return 1
    print(f"{len(entries)} sounds ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
