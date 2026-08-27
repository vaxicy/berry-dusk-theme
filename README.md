<p align="center">
  <img src="store-assets/icon.png" width="128" alt="Berry Dusk Theme icon">
</p>

<h1 align="center">Berry Dusk Theme</h1>

<p align="center">A warm berry-inspired Chrome theme that wraps your browser in a soft raspberry-sunset palette — deep plum, gentle rose, coral pink, and creamy evening light.</p>

## Overview

Berry Dusk is a color-based Chrome theme created for a cozy, slightly vintage dusk atmosphere. It is designed to feel warm, elegant, and comfortable for everyday browsing, without loud neon saturation or busy imagery. The mood comes entirely from a balanced berry-to-cream gradient across the browser UI.

## Design Concept

The theme is built around four core colors mapped to real browser UI regions:

| Color | Hex | Role in the browser |
|-------|-----|---------------------|
| Deep Berry | `#601D49` | Browser frame, tab background text, bookmark text, new-tab header, toolbar/omnibox icons |
| Berry Rose | `#BD5579` | Buttons, control backgrounds, new-tab links, omnibox focus border |
| Soft Coral Pink | `#EA9D9D` | Toolbar, omnibox border, background-tab tint |
| Warm Cream | `#FFF4D9` | Active tab, new-tab-page background, omnibox background text |

The visual hierarchy flows from Deep Berry at the frame, through Berry Rose and Soft Coral Pink, up to Warm Cream on the active tab — like a calm plum-colored evening sky fading into a warm sunset glow. Text and icon colors are tuned per region so dark frames use creamy text while light toolbars use deep berry text, keeping clear contrast across tabs, bookmarks, and the address bar.

## Color Palette

- `#601D49` — Deep Berry
- `#BD5579` — Berry Rose
- `#EA9D9D` — Soft Coral Pink
- `#FFF4D9` — Warm Cream

## Features

- Warm berry-inspired color palette with a balanced berry-to-cream gradient
- Cozy, slightly vintage dusk aesthetic — no wallpapers, no clutter
- Carefully balanced tab and toolbar contrast for comfortable everyday reading
- Clean and distraction-free new-tab page
- Pure color theme: no scripts, no permissions, nothing collected

## Installation

### Load unpacked (local)

1. Download or clone this repository.
2. Open `chrome://extensions` in Chrome.
3. Enable **Developer mode** (top-right toggle).
4. Click **Load unpacked** and select this project folder.

### Chrome Web Store

Package the folder as a `.zip` (or use `chrome://extensions` → **Pack extension**) and upload it through the Chrome Web Store Developer Dashboard. The store listing uses the assets under `store-assets/` (icon, screenshots, and promo tiles).

## Files

| File | Description |
|------|-------------|
| `manifest.json` | Chrome theme manifest (MV3) with inline `theme` config |
| `store-assets/icon.png` | Chrome Web Store icon (128x128) |
| `store-assets/screenshots/en/` | Store listing screenshot (1280x800) |
| `store-assets/promo/` | Promo tiles (440x280 and 1400x560) |
| `store-assets/store-description.txt` | Store listing detailed description (English) |

## License

Non-Commercial License. See [LICENSE](LICENSE) for details.
