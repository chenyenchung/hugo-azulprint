# hugo-azulprint — a Hugo theme

`azulprint` is a quietly icy theme for academic profile sites built with Hugo.

Homepage is composed from **section archetypes** — reusable kinds you can
reorder, toggle, or extend without forking the theme. Nine archetypes ship
out of the box (hero, about, research, skills, publications, awards, talks, posts, contact);
add your own by dropping a partial under `layouts/partials/sections/<kind>.html`.

The `exampleSite/` is populated as [Barbara McClintock's personal site](https://chenyenchung.github.io/hugo-azulprint/)
to give you a feel of how it would look like. Replace its contents with your own when you adopt the theme.

## Quick start

Requires Hugo ≥ 0.126 (extended not needed).

```bash
hugo new site mysite --format yaml
cd mysite
git init
git submodule add https://github.com/chenyenchung/hugo-azulprint themes/hugo-azulprint
cp -R themes/hugo-azulprint/exampleSite/. .     # starter config + content
hugo server
```

`--format yaml` matters: Hugo reads only one config file, and `hugo.toml` would
win over the exampleSite's `hugo.yaml`. If you already have a `hugo.toml`,
delete it (or move its settings into `hugo.yaml`).

Then make it yours, roughly in this order:

1. `data/profile.yaml` — your name, email, links, portrait.
2. `content/` — hero intro, about, research, contact. Delete the example
   `content/posts/` and `content/tags/` if you don't want them.
3. `data/publications.yaml` and `data/awards.yaml` — your entries (see below).
4. `hugo.yaml` — look and layout only (palette, sections); rarely touched after.

### Where things live

| You want to change…                         | Edit                          |
|---------------------------------------------|-------------------------------|
| who you are (name, email, links, portrait)  | `data/profile.yaml`           |
| what the pages say                          | `content/*.md`                |
| your publications / awards                  | `data/publications.yaml`, `data/awards.yaml` |
| how the site looks, which sections and in what order | `hugo.yaml`          |

Files under `content/publications/<slug>/` are generated — edit the YAML in
`data/` instead.

## Content model

Most "data" lives in front matter (YAML) so it's easy to edit without writing
template syntax. Prose sections (about, post bodies) live in Markdown body.

| Section      | Where the data is                          |
|--------------|--------------------------------------------|
| Hero         | `content/hero.md` Markdown body (intro) + front matter (`keywords`); identity in `data/profile.yaml` — `name`, `email`, `scholar`, `cv`, `portrait` |
| About        | `content/_index.md` Markdown body; optional `aside` in its front matter |
| Research     | `content/research.md` front matter (list of `interests`) |
| Skills       | `content/skills.md` front matter (list of `groups`, each `{ label, items }`); opt in with `{ kind: skills, page: "skills" }` |
| Publications | `data/publications.yaml` (DOI list) → per-DOI pages via the theme's `scripts/build-publications.py` |
| Awards       | `data/awards.yaml` (entry list) — read directly at build time, no script |
| Talks        | `data/talks.yaml` (entry list) — read directly at build time, no script |
| Posts        | `content/posts/*.md`                       |
| Contact      | `content/contact.md` front matter (list of `links`); email from `data/profile.yaml` |

Pages that only feed a homepage section (`hero.md`, `skills.md`) need
`build: { render: never, list: local }` in their front matter, or Hugo also
publishes them as stray standalone pages.

## Section archetypes

The homepage iterates over `params.sections`:

```yaml
params:
  sections:
    - { kind: hero,         id: hero,         page: "hero",         unnumbered: true }
    - { kind: about,        id: about,        page: "/" }
    - { kind: research,     id: research,     page: "research" }
    - { kind: publications, id: publications, page: "publications" }
    - { kind: awards,       id: awards,       page: "awards" }
    - { kind: posts,        id: posts,        section: "posts",        navURL: "/posts/" }
    - { kind: contact,      id: contact,      page: "contact" }
```

Per-entry keys: `kind` (required, picks the renderer), `id` (anchor), `page`
(content page to read), `section` (Hugo section name for list-style sources),
`data` (data file name), `label` (overrides the section heading on the
homepage; the standalone page — e.g. `/publications/` — keeps its own
`title`), `num` (overrides auto-numbering, e.g. `"Appendix"`),
`unnumbered: true`, `hidden: true`, and the nav keys below.

A section with nothing to show (e.g. no `featured` awards yet) is skipped
entirely: no empty heading, no gap in the `§` numbering, no nav link.

Set `params.sectionNumbers: false` to drop the `§N` markers site-wide.

Label resolution order: entry `label` → linked page's front-matter `label`
→ i18n key `section_<kind>` → humanized kind. So `{ kind: publications,
label: "Featured publications" }` renames the homepage heading without
touching `/publications/`.

Reorder, hide, or duplicate entries freely. If `params.sections` is unset, the
default list above ships in `data/azulprint_defaults.yaml`.

### Navigation

The top nav is built from the same list, so it never drifts from the page:
every visible section except `hero` gets a link to `/#<id>`, in section order.

| Entry key            | Effect                                          |
|----------------------|-------------------------------------------------|
| `nav: false`         | leave this section out of the nav               |
| `nav: "Text"`        | link text (default: i18n `nav_<kind>`, e.g. "Research") |
| `navURL: "/publications/"` | link somewhere else (e.g. the full list page) |

`menu.main` adds *extra* links after the section links — CV, external
profiles. Entries whose URL duplicates a section link are dropped, and an
entry pointing at `/#something` with no matching section triggers a build
warning.

```yaml
menu:
  main:
    - { name: "CV", url: "/cv.pdf", weight: 10 }
```

### Adding a new section

1. Create `layouts/partials/sections/<kind>.html` in your site (Hugo picks
   site-level partials over theme partials automatically).
2. Add an entry to `params.sections` with `kind: <kind>`.
3. Optionally add an i18n key `section_<kind>` for the default label.

The renderer receives a context dict: `kind`, `id`, `num`, `label`, `page`,
`section`, `params` (extra kwargs from the entry), `Site`, `ctx` (root page).

## Theming

```yaml
params:
  palette: "clinical"   # "clinical" | "frost" | "frost-max" | "glacier"
  density: "regular"    # "compact" | "regular" | "airy"
  # accent: "#2a6486"   # optional one-color override
```

All palettes share the same icy, high-contrast register — they differ in how
blue the background pulls and how dark the accent runs. `clinical` is the
most neutral; `frost-max` is the highest-contrast.

## Profile (who the site is about)

Identity is content, not configuration, so it lives in `data/profile.yaml`
rather than `hugo.yaml`:

```yaml
name:        "Barbara McClintock, PhD"          # full name + degree (portrait initials fallback; footer ©)
description: "…"                                # homepage meta description / link previews
email:       "mcclintock@cshl.example"          # hero + contact section
scholar:     "https://scholar.google.com/..."   # Scholar profile
cv:          "/cv.pdf"                          # CV link (file under static/)
# portrait:  "/portrait.jpg"                    # falls back to initials if unset
# ogImage:   "/og.png"                          # link-preview image; defaults to portrait
authorAliases:                                  # bolded in publication author lists
  - "McClintock, B."
  - "Barbara McClintock"
```

Older sites that set these as `params.author`, `params.email`, …,
`params.publications.authorAliases` keep working; if a value is set in both
places, `data/profile.yaml` wins and the build prints a warning.

## Hero

The hero's intro prose and chips live in `content/hero.md`:

```markdown
---
title: "Hero"
keywords:
  - maize cytogenetics
  - transposable elements
build:
  render: never   # don't emit /hero/ as a standalone page
  list: local
---

Hi, I'm *Barbara McClintock* — a cytogeneticist at **Cold Spring Harbor
Laboratory**.
```

The body is rendered as Markdown — author chooses their own greeting. If
`content/hero.md` is absent, the hero still renders the portrait and links.

The About section's optional callout lives in `content/_index.md` front
matter:

```yaml
---
title: "…"
aside:
  label: "currently"
  body: |
    Mapping controlling elements in maize at **Cold Spring Harbor**.
---
```

`aside.body` is rendered as Markdown. `params.aside` in `hugo.yaml` is used as a
fallback when the front matter has none.

## Page metadata

`description` in `data/profile.yaml` becomes the homepage
`<meta name="description">` and Open Graph description (other pages use their
own `description`). `ogImage` (falling back to `portrait`) is the link-preview
image.

## Blueprint labels

`params.blueprint.coordTL` / `coordBR` set the optional corner labels (e.g.
your affiliation). Unset or `""` hides a label; nothing is shown by default.

## Publications

`data/publications.yaml` is a DOI list with curation flags. Each entry:

```yaml
- doi: "10.1126/science.15739260"   # required
  featured: true                     # eligible for the homepage section
  title: "…"                         # optional; overrides CrossRef's title
  tags: [transposable-elements]      # optional; lists it on /tags/<tag>/
  alt_text: "…"                      # optional one-line note on cards
  description: "…"                   # optional internal note, not rendered
```

The theme's `build-publications.py` fetches CrossRef metadata (title, authors,
venue, year), writes one Hugo page per DOI under `content/publications/<slug>/`
with `build.render = never` and `build.list = local`, and caches responses
under `data/.crossref-cache/`. Those pages are regenerated from the YAML on
every run, so put everything (including `tags`) in `data/publications.yaml`.
`content/publications/_index.md` is created once and then left alone — edit
its title or add an intro freely. Preprints with `10.1101` / `10.48550` DOIs are
labeled "bioRxiv" / "arXiv" automatically.

```yaml
params:
  publications:
    featuredCount: 3                 # top-k newest featured shown on homepage
```

Author names to bold are `authorAliases` in `data/profile.yaml`.

## Awards

`data/awards.yaml` is a flat entry list. Each entry:

```yaml
- title:    "Nobel Prize in Physiology or Medicine"   # required
  year:     1983                                       # required
  org:      "Nobel Foundation"                         # optional
  category: "award"                                    # "award" | "funding"
  featured: true                                       # homepage eligibility
  alt_text: "…"                                        # optional one-line note
  tags:     [transposable-elements]                    # optional; lists it on /tags/<tag>/
```

The theme reads this file at build time (a Hugo
[content adapter](https://gohugo.io/content-management/content-adapters/),
`content/awards/_content.gotmpl` in the theme), so edits appear on the next
`hugo` / `hugo server` run — there is no script to run and nothing generated
to commit. The `category` field drives chip styling on cards.
`content/awards/_index.md` is optional (title, `label`, intro text).

```yaml
params:
  awards:
    featuredCount: 3                 # top-k newest featured shown on homepage
```

## Talks

`data/talks.yaml` is a flat entry list read at build time by the theme's
content adapter (`content/talks/_content.gotmpl`), mirroring awards:

```yaml
- title:    "Controlling elements in maize"           # required
  year:     1951                                      # required
  venue:    "Cold Spring Harbor Symposium"            # optional (`event` also accepted)
  location: "Cold Spring Harbor, NY"                  # optional
  category: "invited"                                 # invited | keynote | selected | oral | poster | talk
  url:      "https://example.org/slides"              # optional
  featured: true                                      # homepage eligibility
  alt_text: "…"                                       # optional one-line note
  tags:     [transposable-elements]                   # optional; lists it on /tags/<tag>/
```

```yaml
params:
  talks:
    featuredCount: 3                 # top-k newest featured shown on homepage
```

## Other configuration

```yaml
params:
  postsLimit: 3                                   # homepage post cards cap
  dateFormats:
    postSingle: "January 2, 2006"
    postList:   "Jan 2, 2006"
    postCard:   "02 Jan 2006"
    footer:     "02 Jan 2006"
  linkExternalNewTab: true                        # see below
  fonts: { url: "" }                              # override Google Fonts <link>
  brandFont:                                      # optional font for the nav brand only
    url:    "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@600&display=swap"
    family: "'IBM Plex Sans', system-ui, sans-serif"
  sectionNumbers: false                           # drop the §N markers
  rss:   { enabled: true }
```

**External links.** One rule applies everywhere (Markdown, hero, publications,
contact, nav): a link to another site opens in a new tab unless
`linkExternalNewTab: false`. A contact item's `external: true|false` overrides
the detection for that link.

## Override partials (empty by default)

Drop any of these in your site `layouts/partials/` to inject content:

| Partial               | Called from           | Use for                          |
|-----------------------|-----------------------|----------------------------------|
| `head-extra.html`     | start of `<head>`     | preconnects, early styles        |
| `head-custom.html`    | end of `<head>`       | extra meta, structured data      |
| `body-start.html`     | first child of body   | skip-link, analytics             |
| `body-end.html`       | last child of body    | deferred scripts, analytics      |
| `nav-custom.html`     | end of `<nav>`        | extra nav links                  |
| `footer-custom.html`  | end of `<footer>`     | sponsor logos, legal links       |

## Render hooks

Default render hooks ship under `layouts/_default/_markup/` for links,
images, code blocks, and headings. Override any of them in your site to
customize how Markdown content renders.

## i18n

Every piece of visible wording the theme adds — section headings, nav text,
"all publications", award chips ("award" / "funding"), the hero's "scholar" /
"cv.pdf" links, screen-reader labels, the footer — lives in the theme's
`i18n/en.yaml`; templates hard-code none of it.

- **Reword** (still English): add `i18n/en.yaml` to your site with just the
  keys you want to change, e.g. `hero_cv_link: "CV"`.
- **Translate**: set `locale: de` (and `defaultContentLanguage: de`) and add
  `i18n/de.yaml`. Keys you don't translate fall back to the theme's English,
  so a partial translation never leaves blank labels.
- **Award categories** beyond `award` / `funding`: add
  `award_category_<name>`; without one, the category shows as written.

Dates use the Go layouts in `params.dateFormats` and are printed with month
names in the site's language.

## Scripts

The helper scripts ship with the theme, so every site runs the same,
up-to-date copy — don't copy them into your site. Run them from anywhere
inside your site (they find the site root by looking for `hugo.yaml`/`hugo.toml`;
`--site PATH` overrides):

```bash
pip install -r themes/hugo-azulprint/scripts/requirements.txt

python themes/hugo-azulprint/scripts/build-publications.py   # data/publications.yaml → content/publications/<slug>/
python themes/hugo-azulprint/scripts/build-tags.py           # one /tags/<tag>/ page per tag in use
python themes/hugo-azulprint/scripts/fetch-publications.py --orcid 0000-…   # one-time bootstrap
```

- `build-publications.py` enriches each DOI from CrossRef, caches responses
  under `data/.crossref-cache/`, and prunes pages for removed DOIs. Set
  `CROSSREF_MAILTO=you@example.org` to identify yourself to CrossRef. Re-run
  it after editing `data/publications.yaml`.
- `build-tags.py` creates a term page for every tag used in content front
  matter, research `interests[].tag`, and `tags:` in `data/awards.yaml` /
  `data/publications.yaml`; it asks before pruning unused ones.
- `fetch-publications.py` bootstraps `data/publications.yaml` from an ORCID
  or Google Scholar profile (resolves each work to a DOI via CrossRef, dedupes
  against the existing file, optionally prompts for `featured`).

Awards need no script (see [Awards](#awards)).

## License

MIT
