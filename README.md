# Shhhpotify

Automatically lowers Spotify's volume when an ad starts playing, so you can keep gaming without the ad blasting your ears. Built with Python, pygetwindow and pycaw.

## The problem

Spotify ads are often much louder than the music. Lowering the whole PC volume is not an option while gaming — the game audio would go down with it. Shhhpotify watches Spotify and lowers **only Spotify's own volume** (through the Windows per-app mixer) to about 10% during ads, then restores it when the music comes back.

It does not block, skip or mute ads — the ad keeps playing, just quieter. It only uses the same per-app volume control Windows already offers.

Two design choices worth noting:

- **No Spotify API, no API key, no login.** Detection comes from the window title alone, so there is nothing to register or authenticate.
- **Works in any language.** Because it recognizes *music* by its `Artist - Track` format instead of matching ad slogans, it does not depend on the language Spotify is set to — an ad in Portuguese, English or Japanese all fall into "not music" the same way.

## How it works

1. **Detecting the ad** — Spotify's window title changes with what is playing: a song shows as `Artist - Track`, while an ad or a paused player shows a fixed title (such as `Spotify Free`). Shhhpotify reads the window titles with `pygetwindow` and recognizes music by its format, so no list of ad titles is needed.
2. **Controlling the volume** — with `pycaw`, it lists the Windows audio sessions, finds the `Spotify.exe` session, and adjusts only that session's volume.
3. **Watching** — a light loop checks the state about once a second, remembers the previous volume, and restores it when the music returns.

## Status

✅ **Finished and working** — tested end to end with real ads: volume drops to ~10% during the ad and comes back to 100% when the music returns, without touching any other app's audio.

- [x] Discover how Spotify's window title behaves during music, ads and pause
- [x] Detect ads from the window title
- [x] List Windows audio sessions and find the Spotify session
- [x] Lower and restore Spotify's volume
- [x] Watcher loop with state (previous volume, ad/music transitions)
- [x] Standalone `.exe` build with PyInstaller

## Tech

- Python 3.13
- [pygetwindow](https://pypi.org/project/PyGetWindow/) — window titles
- [pycaw](https://pypi.org/project/pycaw/) — Windows per-app audio sessions
- [PyInstaller](https://pyinstaller.org/) — standalone executable
- Windows only (per-app volume control is a Windows feature)

## Download

Grab `Shhhpotify.exe` from the [Releases](https://github.com/RafahDP/ShhhPotify/releases) page and run it — no Python needed. Keep Spotify open and playing; Shhhpotify takes care of the rest.

> Windows may show a SmartScreen warning ("Windows protected your PC") because the executable is not code-signed. Click **More info → Run anyway**. Some antivirus may also flag PyInstaller builds as a false positive.

## Running from source

```bash
pip install pygetwindow pycaw
python shhhpotify.py
```

## Building the executable

```bash
pip install pyinstaller
python -m PyInstaller --onefile --name Shhhpotify shhhpotify.py
```

The executable lands in `dist/Shhhpotify.exe`.

## Author

Rafah de Paula — [GitHub](https://github.com/RafahDP) · [LinkedIn](https://www.linkedin.com/in/profissional-rafah-de-paula)
