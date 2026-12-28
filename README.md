# bharatshield.github.io

The public site for **BharatShield** — served at <https://bharatshield.github.io/>.

This repository holds the website only. The specification lives in
[`BharatShield/docs`](https://github.com/BharatShield/docs), and the organisation
profile lives in [`BharatShield/.github`](https://github.com/BharatShield/.github). Weights and adapters are published at
[`huggingface.co/bharatshield`](https://huggingface.co/bharatshield).

## Pages

| URL | File | Purpose |
| :--- | :--- | :--- |
| `/` | `index.html` | Landing page — what BharatShield is, the architecture, how it is built, current status |
| `/architecture/` | `architecture/index.html` | The architecture as a navigable map, each tile linking to its specification |
| `/contributors/` | `contributors/index.html` | The charter volunteers, alphabetical, equal standing |
| any missing path | `404.html` | Not-found page, links back to the overview |

**Clean URLs.** Each page lives in its own directory as `index.html`, so the address bar
shows `/contributors/` rather than `/contributors.html`. All internal links and asset
references are **root-absolute** (`/assets/…`, `/contributors/`) so they resolve correctly
from any depth. Adding a page means adding `<name>/index.html` and linking to `/<name>/`.

## Editing

Plain HTML and one stylesheet (`assets/style.css`). No build step, no framework, and
**no external CDN** — a site about digital sovereignty should not depend on a third-party
script host to render.

Serve locally from the repository root — the root-absolute paths will not resolve from
`file://`:

```bash
python3 -m http.server 8000     # then open http://localhost:8000/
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
