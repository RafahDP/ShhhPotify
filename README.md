# Shhhpotify

> [!WARNING]
> **Projeto em desenvolvimento — este projeto ainda não está concluído.**
> A implementação atual é experimental e incompleta. Nem todas as funcionalidades descritas abaixo estão disponíveis ou foram totalmente testadas.

Automatically lowers Spotify's volume when an ad starts playing, so you can keep gaming without the ad blasting your ears. Built with Python, pygetwindow and pycaw.

## The problem

Spotify ads are often much louder than the music. Lowering the whole PC volume is not an option while gaming — the game audio would go down with it. Shhhpotify watches Spotify and lowers **only Spotify's own volume** (through the Windows per-app mixer) to about 10% during ads, then restores it when the music comes back.

It does not block, skip or mute ads — the ad keeps playing, just quieter. It only uses the same per-app volume control Windows already offers.

## How it works

1. **Detecting the ad** — Spotify's window title changes with what is playing: a song shows as `Artist - Track`, while an ad or a paused player shows a fixed title (such as `Spotify Free`). Shhhpotify reads the window titles with `pygetwindow` and recognizes music by its format, so no list of ad titles is needed.
2. **Controlling the volume** — with `pycaw`, it lists the Windows audio sessions, finds the `Spotify.exe` session, and adjusts only that session's volume.
3. **Watching** — a light loop checks the state about once a second, remembers the previous volume, and restores it when the music returns.

## Status

**Status: não concluído (em desenvolvimento).** Este é um projeto de estudo criado como primeiro projeto prático em Python, e a implementação ainda está incompleta.

- [x] Discover how Spotify's window title behaves during music, ads and pause
- [x] Detect ads from the window title
- [x] List Windows audio sessions and find the Spotify session
- [ ] Lower and restore Spotify's volume
- [ ] Watcher loop with state (previous volume, ad/music transitions)

## Tech

- Python 3.13
- [pygetwindow](https://pypi.org/project/PyGetWindow/) — window titles
- [pycaw](https://pypi.org/project/pycaw/) — Windows per-app audio sessions
- Windows only (per-app volume control is a Windows feature)

## Running it

```bash
pip install pygetwindow pycaw
python shhhpotify.py
```

## Author

Rafah de Paula — [GitHub](https://github.com/RafahDP) · [LinkedIn](https://www.linkedin.com/in/profissional-rafah-de-paula)
