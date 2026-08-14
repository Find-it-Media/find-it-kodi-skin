# Find It Skin for Kodi

<p align="center">
  <img src="media/findit-mark-v2.png" width="180" alt="Find It">
</p>

<p align="center">
  <strong>A cinematic, remote-first Kodi interface built for the sofa.</strong><br>
  Obsidian surfaces, restrained crimson focus, clean artwork and useful context
  without the visual noise of a desktop UI.
</p>

<p align="center">
  <a href="https://github.com/Find-it-Media/find-it-kodi-repository/releases/download/v1.1.1/repository.findit-1.1.1.zip"><strong>Install the Find It repository</strong></a>
  · <a href="https://github.com/Find-it-Media/find-it-kodi-skin/releases/latest">Direct skin ZIP</a>
  · <a href="docs/DESIGN_SYSTEM.md">Design system</a>
  · <a href="docs/ROADMAP.md">Roadmap</a>
  · <a href="https://github.com/Find-it-Media/find-it-kodi-skin/issues">Get help</a>
</p>

![Find It home](docs/screenshots/01-home.png)

## Designed as one coherent experience

Find It replaces Kodi's visible browsing experience with an original streaming
interface while retaining complete Kodi 21 system-window coverage through an
attributed Estuary compatibility foundation.

- Home, Shows, Movies, Lists, Live TV and Settings navigation.
- Five-item cinematic spotlight with word-safe long titles.
- Ten reusable manifest-aware Home shelves.
- Rounded poster and landscape cards with restrained focus lift.
- Six-across media walls and branded Search destinations.
- Full-screen details with native Play, options and artwork actions.
- Live style preview and configurable accent, density and motion.
- Search and power utilities with deterministic remote navigation.
- Channel-first Live TV with recently watched and all-channel EPG rails.
- Accessible contrast, artwork fallbacks and 1080p/4K scaling.

The skin complements `plugin.video.findit`, but remains a normal Kodi skin for
local movies, television, music, live TV, settings and other add-ons.

## The interface

| Shows | Movies |
| --- | --- |
| ![Shows](docs/screenshots/02-shows.png) | ![Movies](docs/screenshots/03-movies.png) |

| Lists | Settings |
| --- | --- |
| ![Lists](docs/screenshots/04-lists.png) | ![Settings](docs/screenshots/05-settings.png) |

| Search | Media wall |
| --- | --- |
| ![Search](docs/screenshots/07-search.png) | ![Media wall](docs/screenshots/08-media-wall.png) |

| Cinematic details |
| --- |
| ![Details](docs/screenshots/06-details.png) |

Screenshots are captured at 2560×1440 from Kodi and are excluded from the
installable archive.

Clean-profile [1080p and 4K visual-regression baselines](docs/VISUAL_REGRESSION.md)
also gate safe-area alignment, focus feedback, and label fit before release.

## Install

### Recommended: Find It repository

Install the Find It repository ZIP once, then choose **Install from repository
→ Find It Repository → Look and feel → Skin → Find It**. Kodi can discover
future skin releases through the same source.

**[Download the Find It Repository ZIP](https://github.com/Find-it-Media/find-it-kodi-repository/releases/download/v1.1.1/repository.findit-1.1.1.zip)**
· [View its source and verification details](https://github.com/Find-it-Media/find-it-kodi-repository)

### Direct ZIP

1. Download `skin.findit-0.3.2.zip` from the
   [latest release](https://github.com/Find-it-Media/find-it-kodi-skin/releases/latest).
2. In Kodi 21, open **Add-ons → Install from zip file**.
3. Select the ZIP and accept Kodi's prompt to switch skins.

Version 0.3.2 is a preview intended for Kodi 21.

## Personalise it

Open the Find It Settings destination or Kodi's skin settings:

- Crimson, white, blue or amber accent.
- Comfortable or compact poster density.
- Rounded or square media corners.
- Focused titles on or off.
- Subtle focus motion or reduced motion.
- Spotlight plot visibility.

The live preview demonstrates the selected colour, media shape and remote focus
treatment before you return to browsing.

## Intentional navigation system

The UI uses three related header tiers:

1. **Home surfaces** carry global Home / Shows / Movies / Lists / Live TV /
   Settings navigation.
2. **Search and media directories** carry a focused title, item count and an
   explicit Back card.
3. **Details** carries the same Find It lockup with one unambiguous Back action.

That keeps focused tasks quiet without making them feel like a different app.

## Build and verify

```bash
python3 -m unittest discover -s tests -v
python3 tools/build_zip.py
unzip -t dist/skin.findit-0.3.2.zip
```

Start with the [vision](docs/VISION.md), [design system](docs/DESIGN_SYSTEM.md),
[implementation guide](docs/IMPLEMENTATION.md), [roadmap](docs/ROADMAP.md) and
[changelog](CHANGELOG.md).

## Original work and attribution

This project does not copy Netflix code, assets, logos, sounds, exact layouts or
trade dress. “Streaming-style” means a clear 10-foot interface with horizontal
rails and immediate focus feedback.

The XML/code foundation is licensed under [GPL-2.0](LICENSE). Inherited Estuary
artwork is CC BY-SA 4.0; bundled fonts and full attribution are recorded in
[NOTICE.md](NOTICE.md). Original Find It artwork retains its stated terms.
