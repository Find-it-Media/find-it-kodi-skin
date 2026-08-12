# Design system

These are initial tokens for prototyping. They should be implemented centrally
through Kodi colour, variable, and include files rather than repeated literals.

## Colour

| Token | Value | Use |
| --- | --- | --- |
| `surface.base` | `#FF141414` | Primary background |
| `surface.raised` | `#FF101113` | Cards, trays, and dialogs |
| `surface.focus` | `#FF18191D` | Focused dark surface |
| `text.primary` | `#FFFFFFFF` | Titles and active labels |
| `text.secondary` | `#FFB3B3B3` | Metadata and helper text |
| `text.disabled` | `#FF626A75` | Unavailable controls |
| `accent.primary` | `#FFE50914` | Find It focus accent |
| `state.success` | `#FF50C878` | Completed and available |
| `state.warning` | `#FFF0B44D` | Warnings and partial state |
| `state.danger` | `#FFE45B5B` | Destructive or failed state |

Prefer solid surfaces. Use a single restrained dark scrim only when required
for text over fanart; do not use decorative gradients or glass effects.

## Spacing and geometry

Use an 8-pixel base grid at 1920x1080. Standard steps are 8, 16, 24, 32, 48,
64, and 96 pixels. Primary safe margins begin at 72 pixels horizontally and 54
pixels vertically. Media corners are subtly rounded at roughly 8 to 12 pixels,
never pill-shaped; square cards remain available as a user preference.

Focused posters may scale by roughly 4 percent when this does not disrupt the
row. Every focus treatment also needs a high-contrast border or luminance shift.
Only the active shelf may retain its bright artwork, title, and accent baseline;
inactive shelves preserve position without leaving stale focused metadata.

## Typography

Start with a highly legible redistributable sans-serif family with regular,
medium, and bold weights. Bundle it only after its license is recorded. Define
a compact scale for caption, metadata, body, row heading, title, and hero title;
avoid arbitrary font sizes in window XML.

Plots should use comfortable line spacing and a limited measure. Do not use
all-caps for long text. Marquees are a last resort and should start only after a
short delay.

## Motion

Focus and tray transitions should normally complete within 120–180 ms. Page
changes may use a restrained 180–240 ms fade. Provide reduced-motion and
low-performance settings that remove scaling and fanart crossfades.

## Spatial system

- Use a 72 px outer safe-area gutter on the 1920×1080 design canvas.
- Separate the 108 px global header from page content with 16 px of air.
- Use 24 px as the standard gap between stacked sections and 16 px inside
  compact control groups.
- Horizontal rails end inside the safe area. When more content exists, show a
  conditional continuation fade and direction cue instead of a clipped card.
- Rounded media masks and bordered button textures provide restrained corner
  treatment; active remote focus combines a subtle 103% lift with the selected
  accent baseline.
- Settings previews demonstrate actual component states instead of decorative
  brand artwork. Pair unfocused and focused cards with a named focus treatment,
  colour swatch, and readable chips; align preview and actions to one baseline.

## Core components

- Horizontal primary navigation
- Five-item spotlight hero
- Page title and breadcrumb
- Poster card and landscape card
- Horizontal content rail
- Poster wall/grid
- Metadata strip
- Progress bar and watched state
- Primary/secondary action row
- Information panel
- Episode row
- Dialog sheet
- Empty, loading, and error states
- Toast/notification presentation

Each component needs focused, unfocused, disabled, unavailable-art, and long-
label states before it is reused broadly.

Video information is a full-screen continuation of browsing rather than a
detached utility dialog. Backdrop, poster, title, metadata, plot, progress and
actions share one hierarchy; native Kodi action IDs remain the behaviour layer.

Find It plugin directories use the same 112 px branded header and 72 px safe
area as Home. Search destinations are landscape cards; movie/show results use
a six-across poster wall. Generic Kodi breadcrumbs, clock, sort label, back
folder artwork, and footer chrome stay hidden on this branded surface.

Header chrome has three intentional tiers: Home carries global navigation;
Search and media directories use a focused title plus item count and explicit
BACK card; Details uses the same logo lockup with a single BACK affordance.

The spotlight carousel uses a visually separate editorial dock. Every preview
must name the item and show a clear active state; artwork-only thumbnails are
not sufficient navigation at television distance.
