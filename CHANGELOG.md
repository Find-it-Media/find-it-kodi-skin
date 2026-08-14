# Changelog

## 0.3.2 - 2026-08-14

- Replaced the Live TV launcher grid with channel-first, EPG-aware rails.
- Added Recently Watched ordering, a scrollable full channel line-up, channel
  logos, current-program titles, and live progress at a glance.
- Reduced the page to one secondary Guide action and moved setup and playback
  tools back to Settings → Integrations.

## 0.3.1 - 2026-08-14

- Added TheIntroDB to the Live TV playback-tools row with a dedicated remote
  action for intro, recap, credits, and preview skipping.
- Rebalanced the enhancement row to four equal cards without exceeding the
  established safe area.

## 0.3.0 - 2026-08-14

- Added Live TV as a first-class top navigation destination.
- Added an original remote-first PVR launch surface for channels, guide,
  recordings, timers, IPTV Simple setup, official Trakt, and TVTunes.
- Added the integration hub to the Find It settings landing page and kept its
  menu/preview panels aligned after the fifth action was introduced.

## 0.2.5 - 2026-08-14

- Kept visual baselines and development documentation out of the installable
  skin archive so documentation edits cannot alter released package bytes.

## 0.2.4 - 2026-08-14

- Widened the Details secondary action so `MORE OPTIONS` remains complete at
  desktop and TV scaling.
- Recorded populated-profile directional, context, and information acceptance.

## 0.2.3 - 2026-08-14

- Added a compact TV-caption type scale for the live style preview.
- Removed 1080p truncation from the accent name, preview copy, and theme chips.
- Added clean 1080p and 4K visual-regression baselines.

## 0.2.2 - 2026-08-14

- Added large-text and enhanced-contrast appearance modes with reset support.
- Applied responsive Find It font and contrast variables across Home, media
  walls, directory chrome, and the details dialog.
- Added long-label and remote-focus contracts for custom media windows.
- Confirmed the clean-profile Kodi 21 skin/add-on launch path.

## 0.2.1 - 2026-08-12

- Removed the remaining blue/orange legacy icon and fanart duplicates.
- Unified the README, Kodi add-on browser, and packaged skin around the flat
  crimson Find It mark and obsidian hero artwork.

## 0.2.0 - 2026-08-10

- Rebuilt Home from the ground up around the approved premium streaming brief.
- Replaced the icon rail with Home, Shows, Movies, Lists, and Settings top
  navigation plus compact search and settings utilities.
- Replaced the redundant utility settings shortcut beside Search with a Power
  button that opens Kodi's native exit, shutdown, timer, suspend, and reboot
  menu according to the capabilities of the device.
- Added a real five-item fanart spotlight with title, rating, genres, plot,
  indicators, and a clear information action.
- Reworked the ambiguous floating spotlight thumbnails into a solid editorial
  dock with readable titles, active position, and remote browsing guidance.
- Rebuilt Featured Picks as taller, wider artwork-over-title tiles, showing
  four comfortable cards at once and scrolling to the fifth without breaking
  titles inside narrow text columns.
- Unified Home, Shows, Movies, Lists, Settings, branding, and utility actions
  around a shared 72-pixel television-safe gutter and 24-pixel section rhythm.
- Added conditional continuation fades and arrows to horizontal rails, plus a
  stronger scrim beneath spotlight navigation labels.
- Rebuilt the Settings landing page with compact descriptive destinations and
  a structured live style preview instead of an oversized decorative mark.
- Turned that preview into a literal media-card demonstration with a focused
  halo, accent edge, readable colour swatch, compact style chips, shared panel
  baseline, and a visible remote-focus rail on the active settings row.
- Replaced generic Kodi Search and media-directory chrome with a branded Find
  It header, safe-area landscape search destinations, and a six-across poster
  wall with clean titles, rounded media, restrained lift, and accent focus.
- Made long spotlight titles wrap across two compact lines at word boundaries,
  removed ambiguous Settings decoration, and simplified Details navigation to
  BACK with clearer MORE OPTIONS and ARTWORK hierarchy.
- Extended word-boundary-safe two-line titles to the media wall instead of
  relying on Kodi's single-line mid-word ellipsis.
- Standardised television naming across section headers as Shows rather than a
  mixture of TV and Series.
- Refined spotlight typography for clean long titles, a deliberately bounded
  synopsis, clearer detail action, and more reliable visual hierarchy.
- Added branded in-row loading feedback and artwork preloading for asynchronous
  spotlight, poster, landscape, and discovery content.
- Rebuilt video information as an original full-screen cinematic Find It
  experience while retaining Kodi-native Play, Browse, Trailer, Artwork,
  Refresh, context-menu, progress, and cast controls.
- Added accent-coloured watch-progress bars to landscape and Continue Watching
  cards.
- Added dedicated discovery cards for genres, collections, smart picks,
  favourites, and providers, with permanent titles and resilient artwork
  fallbacks instead of ambiguous media-card labels.
- Added ten Home shelves and dedicated Shows, Movies, Lists, and Settings
  compositions backed by reusable hero, poster, and landscape includes.
- Replaced the blue palette and glossy branding with obsidian, crimson, white,
  and muted silver tokens plus original Find It hero and compact-mark assets.
- Softened poster and landscape focus from heavy crimson frames to subtle lift,
  full-bright artwork, and a three-pixel crimson baseline.
- Made focused titles, brightness, and accent lines belong only to the active
  shelf so previously selected rows return to clean artwork.
- Added rounded poster and landscape corners across shelves and the folder
  wall, with square cards available as an appearance option.
- Added a dedicated Find It settings category for accent colour, compact
  nine-across shelves, focused titles, reduced motion, spotlight plot, and
  restoring recommended defaults.
- Expanded the skin contract to twelve passing tests.

## 0.1.0 - 2026-08-10

- Established a complete Kodi 21 skin compatibility foundation from Estuary.
- Added the Find It skin identity, metadata, artwork, attribution, and package
  builder.
- Introduced a true-black flat colour system with cyan focus and white selected
  states.
- Rebuilt the home navigation as a narrow icon-only rail with no visible menu
  text.
- Added icon-only Movies, TV Shows, Live TV, Continue Watching, Trending,
  Popular, and Search destinations, backed by direct movie, television, and
  anime poster rails.
- Kept wall view ID 500 aligned with Find It's default and changed media cards
  to square-edged artwork with a crisp focus frame.
- Added XML, integration-contract, privacy, and package regression tests.
