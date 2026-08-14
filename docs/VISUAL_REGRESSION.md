# Visual regression baselines

The committed baselines were captured from Kodi 21.3 with Find It Skin 0.2.3
and Find It 1.2.5 in an isolated, unconfigured profile. They remain the 0.2.5
baseline because later releases change packaging and the Details action only.
They deliberately show the calm empty state before a manifest is added.

| Resolution | Home | Settings preview |
| --- | --- | --- |
| 1920 x 1080 | [Home](visual-baselines/1080p-home.png) | [Settings](visual-baselines/1080p-settings.png) |
| 3840 x 2160 | [Home](visual-baselines/4k-home.png) | [Settings](visual-baselines/4k-settings.png) |

Capture commands use Kodi's synchronous `TakeScreenshot` built-in so the files
contain Kodi's render buffer rather than a desktop-compositor frame. Before a
release, compare safe-area alignment, complete labels, focus ownership, accent
rendering, and layout proportions at both resolutions.
