#!/usr/bin/env python3
"""Generate the AIO screen themes (320x240) used by lcd-theme.

Run again after editing to regenerate the .yaml files.
"""
from pathlib import Path

HOME = Path.home()
THEMES = HOME / ".config/lcd-themes"
MEDIA = THEMES / "media"
FONT = "Noto Sans"

WHITE = "#ffffffff"
LILAC = "#d8b4feff"
PURPLE = "#a855f7ff"
GREY = "#b0a8c0ff"


def text(kind, x, y, size, color, bold=True, body=""):
    return f"""  {kind}:
    bold: {str(bold).lower()}
    color: '{color}'
    enabled: true
    font_family: {FONT}
    font_size: {size}
    italic: false
    position:
      x: {x}
      y: {y}
    text: '{body}'
"""


def metric(name, x, y, size, color, fmt="{value}{unit}", unit="°C", precision=0):
    return f"""    - bold: true
      color: '{color}'
      enabled: true
      font_family: {FONT}
      font_size: {size}
      format_string: '{fmt}'
      italic: false
      name: {name}
      position:
        x: {x}
        y: {y}
      precision: {precision}
      unit: '{unit}'
"""


def label(body, x, y, size, color):
    return f"""  - bold: true
    color: '{color}'
    enabled: true
    font_family: {FONT}
    font_size: {size}
    italic: false
    position:
      x: {x}
      y: {y}
    text: {body}
"""


def theme(bg_path, bg_type, time_, date_, metrics, labels):
    out = "display:\n"
    out += f"  background:\n    path: {bg_path}\n    type: {bg_type}\n"
    out += date_
    out += ("  foreground:\n    alpha: 1.0\n    enabled: false\n    path: ''\n"
            "    position:\n      x: 0\n      y: 0\n")
    out += "  metrics:\n    configs:\n" + "".join(metrics) + "    enabled: true\n"
    out += "  rotation: 0\n"
    out += ("  texts:\n" + "".join(labels)) if labels else "  texts: []\n"
    out += time_
    return out


themes = {}

# 1. Big CPU + GPU temperatures, clock and date on top.
themes["purple-temps"] = theme(
    MEDIA / "purple-gradient.png", "image",
    text("time", 96, 14, 44, WHITE),
    text("date", 132, 70, 16, GREY, bold=False),
    [metric("cpu_temperature", 28, 148, 44, WHITE),
     metric("gpu_temperature", 186, 148, 44, WHITE)],
    [label("CPU", 50, 122, 18, LILAC),
     label("GPU", 208, 122, 18, LILAC)],
)

# 2. Big clock, small temperatures underneath.
themes["purple-clock"] = theme(
    MEDIA / "purple-gradient.png", "image",
    text("time", 62, 52, 72, WHITE),
    text("date", 134, 140, 20, LILAC),
    [metric("cpu_temperature", 30, 200, 20, GREY, fmt="CPU {value}{unit}"),
     metric("gpu_temperature", 190, 200, 20, GREY, fmt="GPU {value}{unit}")],
    [],
)

# 3. Gaming stats: temps plus usage, on near-black.
themes["purple-gaming"] = theme(
    MEDIA / "near-black.png", "image",
    text("time", 10, 8, 24, GREY, bold=False),
    text("date", 260, 14, 16, GREY, bold=False),
    [metric("cpu_temperature", 22, 86, 40, WHITE),
     metric("gpu_temperature", 182, 86, 40, WHITE),
     metric("cpu_usage", 30, 150, 22, PURPLE, fmt="{value}{unit}", unit="%"),
     metric("gpu_usage", 190, 150, 22, PURPLE, fmt="{value}{unit}", unit="%"),
     metric("cpu_frequency", 22, 190, 16, GREY, unit="MHz"),
     metric("gpu_frequency", 182, 190, 16, GREY, unit="MHz")],
    [label("CPU", 48, 60, 18, LILAC),
     label("GPU", 208, 60, 18, LILAC)],
)

# 4. GIF layout used by `lcd-theme shuffle`: clock top-left, temps along the
#    bottom. GIF_PATH is replaced with the GIF picked from the pool.
for old in THEMES.glob("gif-*.yaml"):
    old.unlink()
for name in ["gif"]:
    themes[name] = theme(
        "GIF_PATH", "gif",
        text("time", 8, 4, 26, WHITE),
        text("date", 264, 10, 16, WHITE),
        [metric("cpu_temperature", 8, 212, 18, WHITE, fmt="CPU {value}{unit}"),
         metric("gpu_temperature", 222, 212, 18, WHITE, fmt="GPU {value}{unit}")],
        [],
    )

for name, body in themes.items():
    (THEMES / f"{name}.yaml").write_text(body)
    print("wrote", THEMES / f"{name}.yaml")
