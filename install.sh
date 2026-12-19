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

echo "Installed. Put GIFs in ~/Pictures/lcd-gifs and run: lcd-theme shuffle"
