# Find It for Kodi

Find It is an original cinematic Kodi skin in its design and architecture
phase. The goal is a fast, remote-first interface with near-black surfaces,
flat components, large artwork, quiet typography, and clear focus feedback.

The skin will complement the Find It video add-on while remaining useful for
ordinary Kodi movies, television, music, live TV, settings, and other add-ons.
It will not copy Netflix code, assets, logos, sounds, exact layouts, or trade
dress.

## Current status

This repository is a planning scaffold and is not installable yet. The first
implementation milestone will establish a valid Kodi skin package, shared
design tokens, navigation shell, and safe fallback screens before feature views
are added.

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

## License

The source in this repository is available under the [MIT License](LICENSE).
Third-party typefaces, icons, and other assets may be added only with a
compatible redistributable license recorded beside the asset.
