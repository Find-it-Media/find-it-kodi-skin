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

Home uses a horizontal Home / Shows / Movies / Lists / Live TV / Settings menu. Moving
down enters the active section's spotlight and then its vertically stacked,
horizontally scrolling shelves. Home contains ten shelves; Shows and Movies
prioritise their respective media; Lists combines curated poster shelves with
genre, Smart Pick, favourite, and provider entry points; Settings exposes skin,
add-on, and Kodi controls without media clutter.

The Live TV destination opens directly onto recently watched channels and the
full channel line-up, with current EPG titles and progress shown on every card.
Guide is the only secondary action on that page. Optional playback services remain in Find
It's allowlisted integration route: official Trakt, TVTunes, and TheIntroDB.
TheIntroDB owns its skip overlay, network calls, privacy controls, and settings;
the skin only launches installation or configuration.

`Includes_FindIt.xml` owns the reusable hero, poster shelf, landscape shelf,
permanently labelled discovery shelf, section scroller, and transition
components. `Home.xml` supplies only section composition, content paths,
labels, IDs, and navigation order. Select on media opens its native information
destination, while Back retains Kodi's ordinary window behaviour.

Asynchronous home containers reserve their component geometry while updating,
show a restrained branded loading indicator when no items have arrived, and
preload nearby artwork. Empty optional rows collapse once loading completes.

The visible shell follows a single 72 px safe-area gutter. Reusable rail
components provide a conditional right-edge continuation treatment based on
`Container(...).HasNext`, while Settings uses compact destination controls and
a live style-preview panel tied to the selected accent variable. That preview
shows neighbour cards, a scaled focused card, soft halo, accent baseline,
colour swatch, and readable style chips. Both panels share a baseline, and the
active settings row carries a persistent six-pixel accent rail.

`MyVideoNav.xml` detects `plugin.video.findit` directories and substitutes the
Find It header for generic Kodi chrome. `View_500_Wall.xml` then owns both the
landscape Search destination state and the six-across poster/result wall, with
route-aware headings and branded parent navigation supplied by variables.

Media browsing retains Kodi's standard context and information actions. View
500 is available for movies, shows, seasons, episodes, videos, add-ons,
favourites, and other supported content, matching Find It's forced view ID.
