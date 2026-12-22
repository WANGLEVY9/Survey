# Token spine

## Primitives

- Neutral hue: deep green-gray. Light canvas `#f4f7f5`, raised surface `#ffffff`, primary ink `#172726`.
- Accent: deep teal `#0f766e`; hover `#0b5d57`; tinted surface `#e1efea`.
- Functional domain palette: ADS `#0072b2`, UAV `#e69f00`, Robotics `#009e73`, cross-domain `#cc79a7`.
- Display: `Iowan Old Style`, `Palatino Linotype`, `Book Antiqua`, serif.
- Body: `-apple-system`, `BlinkMacSystemFont`, `Segoe UI`, sans-serif.
- Spacing: 4, 8, 12, 16, 24, 32, 48, 64px.
- Radius: 6px inputs, 10px metric surfaces, 14px dialog, 20px feature panels.
- Motion: 120ms state changes, 220ms dialog; opacity/transform only; reduced-motion removes nonessential motion.

## Semantic light

- Canvas `#f4f7f5`; raised `#ffffff`; sunken `#eaf0ed`; inverse `#173c37`.
- Text `#172726`; secondary `#536461`; tertiary `#73827f`.
- Border `rgba(23, 60, 55, .12)`; strong `rgba(23, 60, 55, .24)`.
- Accent text `#0b5d57`; on-accent `#ffffff`.

## Semantic dark

- Canvas `#101816`; raised `#17211f`; sunken `#0b1210`; overlay `#1d2926`.
- Text `#edf4f1`; secondary `#b0c0bb`; tertiary `#82958f`.
- Border `rgba(237, 244, 241, .13)`; strong `rgba(237, 244, 241, .25)`.
- Accent `#69c6b5`; on-accent `#10201c`; elevation uses white transparency rather than pure gray.

## Component rules

- Metric strip: one large teal-tinted primary value, neutral secondary values, tabular numbers.
- Filter rail: neutral background, accent only for active selections and focus.
- Table rows: 48px minimum; title is the dominant element; domains use text plus a small categorical marker.
- Charts: horizontal bars for categories, line/area for trends, direct labels, no pie or 3D.
- Dialog: 14px radius, right-side wide sheet on desktop, nearly full width on mobile.
