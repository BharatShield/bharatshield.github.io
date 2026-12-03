# bharatshield.github.io

The public site for **BharatShield** — served at <https://bharatshield.github.io/>.

This repository holds the website only. The specification lives in
[`BharatShield/docs`](https://github.com/BharatShield/docs), and the organisation
profile lives in [`BharatShield/.github`](https://github.com/BharatShield/.github).

## Pages

| Page | Purpose |
| :--- | :--- |
| `index.html` | Landing page — what BharatShield is, the architecture, how it is built, current status |
| `contributors.html` | The charter volunteers, listed alphabetically with equal standing |

## Editing

Plain HTML and one stylesheet (`assets/style.css`). No build step, no framework, and
**no external CDN** — a site about digital sovereignty should not depend on a third-party
script host to render.

Serve locally with any static server:

```bash
python3 -m http.server 8000
```

## The architecture diagram

`assets/architecture.svg` is **generated**, not drawn:

```bash
python3 tools/build_diagram.py      # tools/diagram.json -> assets/architecture.svg
```

Edit `tools/diagram.json` — names, roles, pillars, substrate tiles — and rerun. The diagram
then follows the specification instead of drifting behind it. Do not hand-edit the SVG; the
next build overwrites it.

The generator deliberately cannot express a deployed AI model: model tiles are labelled
"model-neutral · licence-gated" and carry no checkpoint name (ADR-0011).

## Cache busting

Stylesheet and diagram URLs carry a version query (`assets/style.css?v=2`). **Bump the
number whenever `assets/style.css` changes** — GitHub Pages serves through a CDN, so a
visitor with a warm cache will otherwise see new markup in old styling. The HTML files
are revalidated on each load; the CSS is what needs the bump.

## Content rules

- **Do not state a deployed AI model.** The model layer is model-neutral until a checkpoint
  passes the licence gate (ADR-0011 in the specification). The architecture diagram is
  captioned accordingly.
- **Keep the contributors list alphabetical** and in identical form for every person.
  No titles, no ordering by seniority.
- **Claims must be traceable to the specification.** If a number appears on this site,
  it should be one the documents support.

## Licence

MIT — see [LICENSE](LICENSE).
