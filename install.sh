#!/bin/bash
# Install lcd-theme by linking it from this repo, so edits here take effect.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
THEMES="$HOME/.config/lcd-themes"

mkdir -p "$HOME/.local/bin" "$THEMES/media" "$HOME/Pictures/lcd-gifs"
ln -sf "$REPO/bin/lcd-theme" "$HOME/.local/bin/lcd-theme"
ln -sf "$REPO/make-themes.py" "$THEMES/make-themes.py"
cp "$REPO"/media/*.png "$THEMES/media/"
python3 "$REPO/make-themes.py"

# Starter GIFs for the pool (never overwrites files already there).
cp -n "$REPO"/gifs/*.gif "$HOME/Pictures/lcd-gifs/"

# OpenRGB: purple fans and RAM, applied at login.
if command -v openrgb >/dev/null; then
    mkdir -p "$HOME/.config/OpenRGB/profiles" "$HOME/.config/autostart"
    cp "$REPO/openrgb/fans-ram-pink.json" "$HOME/.config/OpenRGB/profiles/"
    cp "$REPO/openrgb/openrgb.desktop" "$HOME/.config/autostart/"
fi

echo "Installed. Put GIFs in ~/Pictures/lcd-gifs and run: lcd-theme shuffle"
