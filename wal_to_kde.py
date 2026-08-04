#!/usr/bin/env python3
import json
import os

wal_json_path = os.path.expanduser('~/.cache/wal/colors.json')
if not os.path.exists(wal_json_path):
    print("Arquivo de cores do pywal não encontrado.")
    exit(1)

with open(wal_json_path, 'r') as f:
    data = json.load(f)

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return f"{int(hex_str[0:2], 16)}, {int(hex_str[2:4], 16)}, {int(hex_str[4:6], 16)}"

bg = hex_to_rgb(data['special']['background'])
fg = hex_to_rgb(data['special']['foreground'])
cursor = hex_to_rgb(data['special']['cursor'])

color0 = hex_to_rgb(data['colors']['color0'])
color1 = hex_to_rgb(data['colors']['color1'])
color4 = hex_to_rgb(data['colors']['color4'])
color8 = hex_to_rgb(data['colors']['color8'])

kde_colors = f"""[General]
Name=PywalPlasmaFixed
ColorScheme=PywalPlasmaFixed

[Colors:Window]
BackgroundNormal={bg}
BackgroundAlternate={color0}
ForegroundNormal={fg}
ForegroundInactive={color8}
ForegroundActive={fg}
DecorationFocus={color4}
DecorationHover={color4}

[Colors:View]
BackgroundNormal={bg}
BackgroundAlternate={color0}
ForegroundNormal={fg}
ForegroundInactive={color8}
ForegroundActive={fg}
DecorationFocus={color4}
DecorationHover={color4}

[Colors:Button]
BackgroundNormal={color0}
BackgroundAlternate={bg}
ForegroundNormal={fg}
ForegroundInactive={color8}
DecorationFocus={color4}
DecorationHover={color4}

[Colors:Selection]
BackgroundNormal={color4}
BackgroundAlternate={color4}
ForegroundNormal={bg}
ForegroundInactive={bg}
DecorationFocus={color4}
DecorationHover={color4}

[Colors:Tooltip]
BackgroundNormal={color0}
ForegroundNormal={fg}
DecorationFocus={color4}

[Colors:Complementary]
BackgroundNormal={color1}
BackgroundAlternate={color0}
ForegroundNormal={fg}
ForegroundInactive={color8}
DecorationFocus={color4}
"""

output_dir = os.path.expanduser('~/.local/share/color-schemes')
os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(output_dir, 'PywalPlasmaFixed.colors')
with open(output_path, 'w') as f:
    f.write(kde_colors)

print("Plasma color scheme created!")
