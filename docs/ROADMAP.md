# Delivery roadmap

## Milestone 0 — technical contract

- [x] Support Kodi 21 (Omega) with the matching `xbmc.gui 5.17.0` API.
- Create the valid skin add-on manifest and 1080p directory structure.
- Add XML/schema validation and deterministic zip packaging.
- Define colour, typography, dimensions, variables, and reusable includes.
- Establish licensed placeholder icon/fanart and an asset ledger.

Exit gate: Kodi installs and activates the scaffold, every required base window
has a safe usable fallback, and the package contains no unlicensed assets.

## Milestone 1 — navigation shell

- Implement the global rail, top context, focus model, clock, and profile state.
- Implement Home, shutdown/power, settings, and dialog foundations.
- Add empty, loading, error, and missing-art states.
- Test remote navigation loops and Back behavior.

Exit gate: a user can operate Kodi's basic shell without a mouse or dead end.

## Milestone 2 — video browsing

- Implement horizontal poster/landscape rails and scalable wall views.
- Implement movie, TV-show, season, and episode information layouts.
- Present watched state, resume progress, ratings, plot, cast, and actions.
- Support native Kodi library content and generic video plug-ins.

Exit gate: video browsing and playback are complete without Find It installed.

## Milestone 3 — Find It experience

- Add optional home shortcuts and discovery rails for `plugin.video.findit`.
- Validate Find It's forced wall view, information dialogs, seasons, episodes,
  stream chooser, context actions, and Library Manager.
- Provide artwork fallbacks matching Find It navigation and genre cards.

Exit gate: all current Find It routes remain reachable and readable, with no
skin-only dependency introduced into the video add-on.

## Milestone 4 — breadth and accessibility

- Complete music, pictures, live TV/PVR, games, weather, file manager, and
  system windows required for general Kodi use.
- Add reduced motion, background-art, text-size, and contrast options.
- Test long/localised labels, keyboard, touch where practical, and screen-safe
  areas.

Exit gate: the skin is suitable as a daily driver rather than a single-plugin
demo.

## Milestone 5 — performance and release

- Profile navigation and memory use on modest hardware.
- Texture-pack final assets and validate third-party licenses.
- Run 1080p/4K visual regression and clean-profile upgrade tests.
- Document installation, configuration, screenshots, and known limitations.
- Build, checksum, tag, and publish the first preview release.

Exit gate: an installable preview is reproducible from the public repository.
