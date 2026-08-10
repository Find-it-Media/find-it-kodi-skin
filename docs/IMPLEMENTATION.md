# Implementation notes

## Compatibility foundation

The preview is intentionally based on Kodi 21.3's Estuary window set. Building
only Home and video browsing from scratch would leave essential dialogs,
settings, keyboard input, playback controls, PVR, music, pictures, games, and
recovery paths unavailable. The inherited foundation is documented in
`NOTICE.md` and remains GPL-2.0 licensed.

Visible Find It surfaces are being replaced incrementally with shared original
components. This lets each preview remain safe as an active daily skin.

## Find It contract

- Skin add-on ID: `skin.findit`
- Video add-on ID: `plugin.video.findit`
- Kodi GUI API: `xbmc.gui 5.17.0` (Kodi 21)
- Find It wall view: `500`
- Plug-in root: `plugin://plugin.video.findit/`

The home integration is conditional on `plugin.video.findit` being enabled.
The skin never reads manifest URLs, tokens, databases, or exported library
files. Configuration and legal-content consent remain owned by the video
add-on.

## Interaction model

The home rail displays only Movies, TV Shows, Live TV, and Search icons.
Accessible labels remain in list-item data for narration and diagnostics but
are not rendered visually. Movies and TV Shows expose manifest-derived media
directly through Continue Watching, Recently Viewed, Trending, Popular,
Anticipated, Recommended, New Release, and anime poster rails. Catalogue and
filter navigation remains in the final Browse rail. Select opens the native
information destination, Right moves into the
active content rail, Left opens Kodi settings, and Back retains Kodi's ordinary
window and shutdown behaviour.

Media browsing retains Kodi's standard context and information actions. View
500 is available for movies, shows, seasons, episodes, videos, add-ons,
favourites, and other supported content, matching Find It's forced view ID.
