# Find It for Kodi

Find It is an original cinematic Kodi skin with a fast, remote-first interface,
obsidian surfaces, restrained crimson branding, large artwork, quiet
typography, and clear focus feedback.

The skin will complement the Find It video add-on while remaining useful for
ordinary Kodi movies, television, music, live TV, settings, and other add-ons.
It will not copy Netflix code, assets, logos, sounds, exact layouts, or trade
dress.

## Preview status

Version 0.2.0 is an installable Kodi 21 preview. It provides complete system
window coverage through an attributed Estuary compatibility foundation while
the visible navigation and media experience is replaced with original Find It
components.

The current preview is a ground-up home redesign with a Home / Shows / Movies /
Lists / Settings top menu, a five-item cinematic spotlight, ten reusable Home
shelves, dedicated section layouts, utility search and native power actions, and
rounded poster or landscape cards with active-shelf metadata below the artwork. Wall view
500 remains aligned with the video add-on's default.

## Current interface

| Home | Shows |
| --- | --- |
| ![Find It Home](docs/screenshots/01-home.png) | ![Find It Shows](docs/screenshots/02-shows.png) |
| Movies | Lists |
| ![Find It Movies](docs/screenshots/03-movies.png) | ![Find It Lists](docs/screenshots/04-lists.png) |
| Settings | Details |
| ![Find It Settings](docs/screenshots/05-settings.png) | ![Find It Details](docs/screenshots/06-details.png) |
| Search | Media wall |
| ![Find It Search](docs/screenshots/07-search.png) | ![Find It Media Wall](docs/screenshots/08-media-wall.png) |

Screenshots are captured at 2560×1440 from the current Kodi preview and are
kept as review documentation; they are intentionally excluded from the
installable add-on archive.

## Build and install

```bash
python3 -m unittest discover -s tests -v
python3 tools/build_zip.py
```

Install `dist/skin.findit-0.2.0.zip` through Kodi's **Add-ons → Install from zip
file** screen. Kodi will ask whether to switch to Find It after installation.

## Design goals

- Remote control first, with deterministic directional navigation.
- Cinematic artwork without sacrificing title and focus legibility.
- A small component system instead of one-off XML per screen.
- Consistent poster walls, horizontal rails, detail views, and episode rows.
- A full-screen cinematic information experience with native playback actions,
  progress, backdrop, poster, plot, and cast presentation.
- A dedicated Find It settings page with four accent choices, comfortable or
  compact poster density, square or rounded media, title visibility, and a
  reduced-motion option.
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
