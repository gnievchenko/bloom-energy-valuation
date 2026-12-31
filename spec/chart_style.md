# House Chart Style Specification

These rules apply to every chart in any medium (SVG, HTML, PNG, Excel).

## Layout
- White background (`#FFFFFF`), no outer frame, and no title inside the image (the caption carries it).
- Light-grey horizontal gridlines only (`#E5E5E5`). No left, top, or right axis lines, and a thin grey baseline at 0 (`#8A8A8A`).
- The y-axis unit label is horizontal, above the top gridline, with its left edge flush with the axis numbers. Never rotate it.
- The x-axis title is centred below the labels in regular weight.
- The legend is one centred row below the chart, with small square swatches and no frame. It never overlaps the axis labels. If a dashed line is shown with a dashed swatch in the legend, do **not** write `(dashed)` in its label or description.
- Text is Helvetica or Arial, about 10–11 pt, dark grey (`#333333`), with thousands separators on the y-axis.

## X-Axis
- **Bar charts**: tick marks at every category boundary, including the outer edges, with labels centred under the bars.
- **Line and scatter charts**: tick marks on the data points, under the labels only. No minor ticks.
- Labels start at the first data year (e.g., `2026, 2029, 2032, 2035`), with an agreed uniform interval.
- For estimated historical years in a mixed historical + estimate chart, do **not** hatch the bar—put `(est)` next to the year label on the x-axis (e.g., `2024 (est)`) and shade the estimate bars down to reduced opacity (`~55%–60%`, e.g., `fill-opacity: 0.58`).

## Colours (In Order)
| # | Name | Hex | Project Category Lock |
| :-: | :--- | :---: | :--- |
| 1 | Coral red | `#E34948` | OCGT (Aero) · Claude (in cross-model overlays) |
| 2 | Clear blue | `#2A78D6` | Bloom SOFC / BoP / CapEx · Gemini (in cross-model overlays) |
| 3 | Amber | `#EDA100` | Engine (ICE) / Fuel |
| 4 | Green-teal | `#1BAF7A` | SOFC Stack · ChatGPT (in cross-model overlays) |
| 5 | Pink | `#E87BA4` | Reserved |
| 6 | Dark green | `#008300` | Reserved |
| 7 | Indigo | `#4A3AA7` | On-Site CCGT |
| — | Other / residual (always last) | `#9A9A9A` | Install cost (top of stacked bar) / O&M |
| — | Total / reference line | `#52514E` | Product ASP line |
| — | Gridlines | `#E5E5E5` | Horizontal gridlines only |
| — | Axis baseline and ticks | `#8A8A8A` | Baseline at 0 & ticks |
| — | Text | `#333333` | All labels & body text |

- A single series is blue; two series are red vs. blue.
- Ordered data (e.g., Low / Medium / High LR) uses a light-to-dark ramp of one hue (`#8CB8ED → #2A78D6 → #15437D`).
- A category keeps its colour throughout the project. Never use library default palettes.

## Marks and Data
- **Stacked bars**: the dominant series sits at the bottom and grey (`#9A9A9A`) on top. Bar width is `0.8`, with no outlines, and the y-axis starts at `0`.
- **Lines**: about `2 pt`, no markers.
- **Estimates vs. historicals**: if a chart includes **both** historical data and estimates, shade the estimates slightly out (`fill-opacity: 0.58`) so historical actuals stand out visually. If a chart consists **only** of estimates/projections, render bars and blocks at full opacity (`1.0`).
- **Policy variants / alternate sources**: use the parent colour, with white diagonal hatching for non-year policy bars (e.g., §48E ITC) or dashes for lines, and give them their own legend entry.
- **Missing data**: leave a true gap, never interpolated.
- **Caveats**: go in the caption (never duplicated inside the chart). Line charts may carry short grey annotations.

## Excel Rules
- Put the unit label in the chart title slot, top left.
- Legend must not overlay the chart.
- Set axis position to "between tick marks" for bars and "on tick marks" for lines.
- Leave gaps as empty cells, not `#N/A`.
- Never round-trip the delivered `.xlsx` file through LibreOffice (it strips formatting).
