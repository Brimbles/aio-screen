# aio-screen

Layouts and a GIF shuffler for the 320×240 screen on a Thermalright Frozen Warframe 240 AIO (USB `0416:5302`), on Linux.

It sits on top of [Thermalright LCD Control](https://github.com/rejeb/thermalright-lcd-control), which must be installed first. That app has no remote control, so `lcd-theme` writes the app's config and restarts it minimised in the tray. Nothing runs on its own: the screen only changes when you run the command.

## Install

```bash
./install.sh
```

This links `lcd-theme` into `~/.local/bin`, copies the backgrounds, and generates the layouts into `~/.config/lcd-themes`.

## Use

| Command | What it does |
|---|---|
| `lcd-theme shuffle` | Show a random GIF from the pool, with clock, date and CPU/GPU temps |
| `lcd-theme purple-temps` | Big CPU and GPU temperatures, clock and date |
| `lcd-theme purple-clock` | Big clock and date, small temperatures |
| `lcd-theme purple-gaming` | Temps, usage and clock speeds for CPU and GPU |
| `lcd-theme original` | The app's default theme |
| `lcd-theme` | Show what's on screen and list the layouts |

Each change takes a few seconds while the app restarts.

## The GIF pool

The pool is the folder `~/Pictures/lcd-gifs`. Add or delete GIFs or short videos (`.mp4`, `.webm`, `.mkv`, `.mov`) there at any time. A clip is cropped to 320×240 at 15 fps, trimmed to 20 seconds, and cached in `~/.config/lcd-themes/media/pool` the first time it's picked.

GIFs aren't included in this repo.

## Changing the layouts

Edit `make-themes.py` (colours, fonts, positions), then run `python3 make-themes.py` and switch to the layout again.

## Requirements

- Thermalright LCD Control 2.1 or later
- `ffmpeg`
- Python 3
