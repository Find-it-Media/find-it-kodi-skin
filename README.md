# Find It for Kodi

Find It is an original cinematic Kodi skin with a fast, remote-first interface,
true-black surfaces, flat components, large artwork, quiet typography, and
clear focus feedback.

The skin will complement the Find It video add-on while remaining useful for
ordinary Kodi movies, television, music, live TV, settings, and other add-ons.
It will not copy Netflix code, assets, logos, sounds, exact layouts, or trade
dress.

## Preview status

Version 0.1.0 is an installable Kodi 21 preview. It provides complete system
window coverage through an attributed Estuary compatibility foundation while
the visible navigation and media experience is replaced with original Find It
components.

The first preview includes a black flat palette and an icon-only Movies / TV
Shows / Live TV / Continue Watching / Trending / Popular / Search home rail.
Each discovery destination opens direct media poster rails for movies,
television, and anime. Square-edged wall view 500 remains aligned with the
video add-on's default.

## Build and install

```bash
python3 -m unittest discover -s tests -v
python3 tools/build_zip.py
```

Install `dist/skin.findit-0.1.0.zip` through Kodi's **Add-ons → Install from zip
file** screen. Kodi will ask whether to switch to Find It after installation.

## Design goals

- Remote control first, with deterministic directional navigation.
- Cinematic artwork without sacrificing title and focus legibility.
- A small component system instead of one-off XML per screen.
- Consistent poster walls, horizontal rails, detail views, and episode rows.
- Smooth performance on modest Kodi hardware at both 1080p and 4K.
- Accessible contrast, scalable type, reduced-motion options, and useful
  missing-art fallbacks.
- Optional Find It add-on shortcuts with graceful absence handling.

Start with the [product vision](docs/VISION.md),
[design system](docs/DESIGN_SYSTEM.md), and [delivery roadmap](docs/ROADMAP.md).

## Licensing and attribution

The skin's XML/code foundation is licensed under
[GNU GPL version 2](LICENSE). Inherited Estuary artwork is CC BY-SA 4.0; bundled
font notices and complete attribution are recorded in [NOTICE.md](NOTICE.md).
Original Find It add-on artwork retains its MIT terms.
