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

## RGB lighting (OpenRGB)

`openrgb/fans-ram-pink.json` is an OpenRGB profile that sets the case's 5 ARGB fans (on the Gigabyte A520I AC's RGB Fusion 2 header, sized to 80 LEDs) and both ENE RGB RAM sticks to static purple (`#800080`). `install.sh` copies it into `~/.config/OpenRGB/profiles` and adds `openrgb/openrgb.desktop` as a login item, so OpenRGB starts minimised and applies it.

Apply it by hand with:

```bash
openrgb --profile fans-ram-pink
```

The motherboard's RGB controller resets to its own default colour (yellow) when the PC wakes from sleep. `openrgb/openrgb-resume.service` reapplies the profile after every wake. It's a system service, so install it with:

```bash
sudo cp openrgb/openrgb-resume.service /etc/systemd/system/
sudo systemctl enable openrgb-resume.service
```

It runs OpenRGB as the user named in its `User=` line, so change that if yours differs.

The RAM only shows up in OpenRGB with `acpi_enforce_resources=lax` on the kernel command line, because the AMD SMBus is otherwise reserved by ACPI.

## Requirements

- Thermalright LCD Control 2.1 or later
- `ffmpeg`
- Python 3
- OpenRGB (for the lighting profile)
