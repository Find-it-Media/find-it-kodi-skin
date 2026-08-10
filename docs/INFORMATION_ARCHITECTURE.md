# Information architecture

## Global shell

The left navigation rail provides Home, Movies, TV Shows, Search, Library,
Favourites, and Settings. Entries appear only when their Kodi features or data
sources are available. Moving right enters content; moving left from the first
content position returns to the rail.

## Home

Home is a vertical sequence of horizontally browsable rails. Candidate rails
include Continue Watching, Recently Added, Movies, TV Shows, and optional Find
It discovery shortcuts. Users must be able to disable, reorder, or hide optional
rails without editing XML.

## Browse views

- Content hubs use rails for discovery and a full wall for larger collections.
- Movie and show details use fanart, a restrained information block, clear
  primary actions, and related content below.
- Series details lead to seasons and a readable episode list with progress.
- Search exposes the input action immediately and groups results by useful media
  type without hiding a complete result view.

## Find It integration

The skin may offer optional shortcuts into stable `plugin.video.findit` routes
and style its wall/info content particularly well. It must check availability
and omit those controls when the add-on is absent. Manifest configuration,
stream consent, diagnostics, and library management remain owned by the add-on,
not duplicated in skin settings.

## Secondary actions

Use Kodi's information and context/menu actions for details and maintenance.
Do not place every secondary action on media cards. Destructive operations must
remain labelled and confirmed through native-compatible dialogs.
