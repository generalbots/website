# Version history — generalbots.org

**Current version: 1.7.41** (2026-12-22)

This file tracks every change made to the website. Per `AGENTS.md`, any change to
this repository must bump the version and add an entry here in the same commit.

Versioning: **major** = redesign / breaking navigation change, **minor** = new
page or section, **patch** = content, styling or bug fix.

---

## 1.7.41 — 2026-12-22

### Added
- Site-wide GoatCounter analytics (`https://pragmatismo.goatcounter.com/count`, `https://gc.zgo.at/count.js`) in the shared page footer across all 34 HTML pages, including the homepage, blog, magazine, reader, section pages and 404.

### Changed
- Deploy verification now checks that the homepage includes the GoatCounter tag.

---

## 1.7.41 — 2026-12-22

### Changed
- Recaptured `assets/email/gblite-office-2.jpg` (and refreshed `gblite-office.jpg`) from the live homepage `#oficina` section at 2x: full card with balanced dark margins, no clipping on any side.

---

## 1.7.40 — 2026-12-22

### Added
- Brazilian flag image `assets/email/br-flag.png` for the GB Lite announcement email (replaces the CSS color blocks).

---

## 1.7.39 — 2026-12-22

### Added
- Email artwork for the long-form GB Lite announcement in `assets/email/`: homepage section captures `gblite-app.jpg` (Chat/Drive mockup), `gblite-office.jpg` (Oficina/PC verdict table), `gblite-vm.jpg` (virtual machine) and `gblite-engines.jpg` (privacy ladder).

---

## 1.7.38 — 2026-12-22

### Added
- Email hero art for the General Bots Lite announcement in `assets/email/`: `gblite-hero.jpg` (dark prism and glass gears rendered from the homepage `gb-prism-hero`) and `gb-logo-white.png` (white GB mark for dark backgrounds).

---

## 1.7.38 — 2026-12-22

### Added
- Full technical SEO metadata across every indexable page: Open Graph tags with absolute images and dimensions, Twitter/X cards, theme colour, self-referencing canonicals, and `hreflang` alternates for `pt-BR`, `en`, `it`, `ja`, `ko`, `ru` and `x-default`.
- JSON-LD structured data: enhanced Organization, WebSite and SoftwareApplication on the homepage; Blog and CollectionPage/ItemList on `/blog/`; BlogPosting on every article; Periodical, PublicationIssue and CollectionPage/ItemList on `/magazine/`; WebPage/ContactPage on section pages.
- Locale-aware head script that rewrites canonical, `og:url`, `og:locale`, hreflang links and JSON-LD `inLanguage` for locale-prefixed paths.
- Custom `/404.html` (noindex) and `/llms.txt` summary for AI/search discovery.

### Changed
- Shortened the homepage `<title>` and meta description in all ten locale catalogs to recommended search-result lengths, and expanded the short descriptions for `/privacy/`, `/terms/`, `/contact/`, `/hosting/` and `/security/` in all ten catalogs.
- Fixed the wrong canonical URLs on `/privacy/`, `/terms/`, `/contact/`, `/hosting/` and `/security/`, which previously pointed to the homepage.
- Regenerated `sitemap.xml` with all 32 public pages × 6 indexable locale URLs (192 entries) and reciprocal hreflang alternates, refreshed `lastmod` dates.
- Converted the six largest homepage images and alpha masks to WebP (71 KB–772 KB vs. 341 KB–3.7 MB), cutting about 8 MB of image payload while keeping the original files as fallback.
- Deploy verification now also covers localized blog/magazine routes, `/llms.txt`, `/404.html`, `/robots.txt` and the language-neutral OG image.

### Fixed
- Added the missing `lang="pt-BR"` to the homepage `<html>` element.
- Corrected the magazine page's social-card metadata (cover dimensions, alt text, Twitter card, site name and locale).

---

## 1.7.37 — 2026-12-21

### Added
- General Bots Magazine Nº 03 — December 2026 — GB Lite is now featured on `/magazine/` and in the online reader (`?issue=2026-12`), using the supplied HQ PDF and a cover rendered from its first page.
- The reader now limits the PDF-language picker to languages actually shipped for an issue. Issue 3 is Portuguese-only for now; `data-pdf-langs` and `data-cover-langs` fall back to the Portuguese PDF and cover on other locales.

### Changed
- The magazine masthead and carousel now show three editions (October–December 2026), with December first. November and October slide labels, thumbnail labels, the meta description and `og:image` were updated.
- Issue 3 title, eyebrow, description, cover alt text and carousel labels were added to all ten locale catalogs; the edition count, date range and November/October carousel labels were updated in all ten.

---

## 1.7.36 — 2026-12-08

### Fixed
- Restored the missing root `logo.svg` and `logo-text.svg` assets from the previous repository history (no HTML changes).
- Replaced `og-generalbots.png` with a language-neutral social preview image (logo-only, no localized text).

## 1.7.35 — 2026-12-06

### Fixed
- Rebuilt every localized magazine edition: translated paragraphs no longer lose their final lines when another font occupies the page's first font slot, table rows keep their own labels and values, contents entries leave the small “8·Linux” fragment in place, and Japanese, Korean and Chinese bodies keep their real baselines, paragraph spacing and type size instead of collapsing into stacked fragments.
- The online magazine reader now uses all the height available in the browser window; on phones and embedded webviews its open/download card is compact instead of leaving a large empty frame.

---

## 1.7.34 — 2026-12-04

### Fixed
- A translated running head no longer runs into the part that follows it: when “Sommario” is wider than the source “Sumário”, “— continuazione” is pushed right instead of being printed on top of it.

---

## 1.7.33 — 2026-12-04

### Fixed
- Issue 2 contents in every language: `C.1`/`C.2`/`C.3` are recognized as entry markers, subtitle blocks split on sentence ends, and lines that sit ~30 pt apart stay on their own baselines instead of being compressed into the next entry.
- Contents titles no longer print double-spaced (`1 2 M CT X SIZE`): a letter-spaced source run is no longer redrawn from the source glyphs, and a kept run keeps the translation's own spacing.
- Paragraphs are measured on a scratch page and drawn once: `insert_textbox` paints the lines that fit even when it reports “doesn’t fit”, so the old fit loop left overlapping copies (German page 33 and others).
- A one-line extraction fragment inside a paragraph (the italic `8.Linux` in the contents) is no longer drawn on top of the redrawn line.

---

## 1.7.32 — 2026-12-04

### Fixed
- Contents pages in every language: entries are anchored on their `#NN` number or on the translated research-note abbreviation (`N.P.`, `N.R.`, `R.N.`), so French, Spanish and English titles no longer bleed into the next entry.
- Paragraph text is placed from the measured baselines instead of the loose extraction box, so a headline no longer climbs onto the running eyebrow (issue 1, infographic page).
- A spread element extracted twice (the italic `8.Linux` in a headline) is drawn once; the duplicated run no longer prints over the redrawn line.

---

## 1.7.31 — 2026-12-03

### Fixed
- Rebuilt the 18 localized magazine PDFs again: running heads, table-of-contents entries, bilingual headlines and CJK paragraphs no longer overlap. Each run is fitted to its own design box (letter spacing tightens before the type shrinks), a line the box swallowed is no longer drawn twice, contents entries are anchored on their `#NN` marker, and Japanese/Chinese/Korean text wraps on CJK boundaries instead of mid-word.
- Each issue now has a localized cover JPEG per language (`cover-2026-10-<lang>.jpg`, `cover-2026-11-<lang>.jpg`). The magazine page swaps the cover and the thumbnails together with the language selector, so the artwork matches the PDF being offered.

---

## 1.7.30 — 2026-12-03

### Fixed
- Replaced the broken Japanese translation of the offline-storage note ("Suas conversas ficam neste computador. Funciona sem internet.") with "会話はこのコンピューターに保存されます。インターネットなしで動作します。", and fixed the corrupted Japanese strings around the same model-selection card ("このコンピューター内に保存", "キー不要ですぐに使える", "キー不要、制限は少なめ", and the local/API/subscription summary).
- Corrected the same offline note in Spanish, French, German and Simplified Chinese, which had mixed or wrong translations.

---

## 1.7.29 — 2026-12-03

### Added
- `sitemap.xml` now declares `xhtml:link` alternates for every URL: `pt-BR` (default path), `en`, `it`, `ja` (`/jp/`), `ko` and `ru`, with `x-default` pointing to the English version.

### Fixed
- `/jp/` is now treated as Japanese everywhere (head detector and `js/i18n.js`), so the path resolves to `ja` instead of falling back to another locale.
- Homepage asset references are root-relative, so the x-dc runtime, fonts and images load on `/en/`, `/jp/`, `/it/`, `/ko/` and `/ru/` instead of returning HTML for `/en/assets/...`.
- Deploy verification now checks `/en/`, `/en/blog/`, `/jp/`, `/it/`, `/ko/` and `/ru/`.

---

## 1.7.28 — 2026-12-03

### Changed
- Removed "Lite" from the homepage SEO title, OG/Twitter title and structured-data site name, and from the same title keys in all ten locales; the homepage body still presents the General Bots Lite edition. Page descriptions keep "General Bots Lite" because they describe that edition.

---

## 1.7.27 — 2026-12-03

### Fixed
- The online reader no longer inverts the magazine's colours in light mode. The site's dark-first theme inverts the page body; the PDF iframe now receives the same compensating filter as images and video, so the artwork keeps its original colours.

## 1.7.26 — 2026-12-03

### Fixed
- Rebuilt all 18 localized magazine PDFs: the earlier editions had overlapping or ghosted text in running headers, footers and section openers, and issue 1's bitmap cover was never translated. Each paragraph is now redrawn from the source glyph boxes, keeping its size, leading, colour, tracking, justification and left/right anchors; bilingual headlines and the small gold folios in the big section numerals are restored.
- Issue 1's cover now shows the localized masthead, kicker, credits, subtitle, manifesto strip and section list over the original artwork.
- Text rendered with deflated Type3 font sizes now uses the measured optical size instead of 0.7 pt; micro-labels no longer collapse to unreadable text.
- Corrected five misplaced translation fragments (one English, two Korean, one Russian) where a short pull-quote had been replaced by a paragraph.

## 1.7.25 — 2026-12-02

### Added
- Every magazine issue now ships a PDF in all ten supported languages: `general-bots-magazine-<issue>-pt|en|es|fr|de|ja|zh-cn|it|ko|ru.pdf`. The translated editions keep the original layout, artwork and pagination; only the text is replaced.

### Changed
- The magazine download follows the site language: `/magazine/` rewrites both download buttons when the language selector or a locale URL changes, so a reader on `/es` gets the Spanish PDF.
- The online reader has a language picker (`magazine.pdf_language`, added to all ten locale catalogs); it defaults to the current UI language, and `?pdflang=` keeps an explicit choice.
- PDF files renamed to the issue-and-language scheme: `general-bots-magazine-2026-10-black-white-issue-1-<lang>.pdf` and `general-bots-magazine-2026-11-horse-issue-2-<lang>.pdf`.

### Fixed
- The magazine viewer no longer stays hidden on mobile: `viewer.html` now loads `js/i18n.js`, which clears `data-i18n-loading` after the catalog is applied.
- Long translated titles no longer overflow the reader header (`text-wrap:balance`, width cap).

---

## 1.7.24 — 2026-12-02

### Added
- `changelog/gblite.json`: the General Bots Lite versions shown on the homepage, newest first, each in the ten site languages (1.1.0 and 1.0.0). The entries come from `release-notes/gblite/<version>.json` in generalbots/generalbots; `.github/scripts/validate_changelog.py` checks the file.
- Changelog dialog: one chip per version in its header. The newest version is selected whenever the dialog opens; picking another chip shows that version.

### Changed
- Homepage: the hero badge ("VERSÃO …"), the platform menu strip, the "Novidades" card, the Windows download tile, the footer label and the changelog dialog read the newest version from `changelog/gblite.json` instead of fixed 1.0.0 text, so they now show General Bots Lite 1.1.0. Card and dialog texts are taken from that file in the page's current language; the labels keep their translation keys, with the number replaced.
- When `changelog/gblite.json` cannot be loaded, the "Novidades" card is hidden and the version labels carry no number.
- `AGENTS.md`: the site structure lists `changelog/gblite.json`.

### Fixed
- Changelog dialog: the bold lead-in of an item is no longer glued to the text after it ("Respostas em tempo realcom…").

---

## 1.7.23 — 2026-12-01

### Changed
- Moved the GitHub clone entry point from the download section to a top-right header badge ("Clone me") linking to the repository, plus the same link inside the mobile menu. The download section no longer carries clone instructions. The copy button and its locales were removed; `gb.clone.label` now uses the short badge wording in all ten locales.

---

## 1.7.22 — 2026-12-01

### Added
- GitHub clone block in the homepage download section: a badge linking to `github.com/generalbots/generalbots`, the `git clone` command and a copy button, translated in all ten locales (`gb.clone.*`).

---

## 1.7.21 — 2026-11-30

### Added
- Prominent security bulletin block in the homepage download section. It reads `security/advisories.json` at runtime and shows the newest advisory, or the translated "no active advisories" state; `security.home_link` was added to all ten locales.

---

## 1.7.20 — 2026-11-30

### Added
- Published the advisory feed URLs on the security page: canonical index, CSAF 2.0 provider metadata and index, OSV index, Atom feed and offline bundle. Added the empty canonical files and `SECURITY.md` with the procedure for registering a new incident.

---

## 1.7.19 — 2026-11-30

### Changed
- Matched the Standard and Forum footer links to the styling of the other footer links (same colour, size, hover and external-link behaviour).

---

## 1.7.18 — 2026-11-30

### Changed
- Renamed the November magazine PDF to `general-bots-magazine-2026-11-02.pdf`, matching the first edition's `general-bots-magazine-2026-10-01.pdf` naming standard. Updated the download link and online viewer to the new path.

---

## 1.7.17 — 2026-11-30

### Changed
- Added a discreet link to the community forum at `https://forum.generalbots.org/` in the site-wide footer, alongside the Standard edition link, translated in all ten locales.

---

## 1.7.16 — 2026-11-30

### Changed
- Renamed the November 2026 magazine PDF from `o-cavalo-de-general-bots-2026-11-41.pdf` to `o-cavalo-de-general-bots-2026-11-2.pdf` so the filename matches issue Nº 02. Updated the download link and the online viewer to the new path; the old URL is no longer served.

---

## 1.7.15 — 2026-11-28

### Changed
- The November 2026 issue of General Bots Magazine is now numbered **Nº 02** (was #41) in the cover caption, eyebrow, thumbnail labels, online reader and all ten locale catalogs. The refreshed cover image was rendered from the v10 PDF, replacing the old "#41" artwork.

---

## 1.7.14 — 2026-11-28

### Fixed
- Made the homepage appearance sliders visible in action: OPACIDADE now scales a stronger background pattern, ESCALA scales the dot and line sizes as well as the spacing, and a small live pattern swatch next to the sliders reflects every change. Fixes issue #18.

---

## 1.7.13 — 2026-11-28

### Added
- A discreet `Standard` link in the site-wide footer pointing to the Standard edition of the website (`standard.generalbots.org`), translated in all ten locales.

---

## 1.7.12 — 2026-11-28

### Fixed
- Eliminated the six SVG path rendering errors in the homepage console: icon templates now declare their dynamic `d` binding via `sc-camel-d` instead of an unresolved `{{ ... }}` placeholder in the attribute, so the browser never parses an invalid path command while the x-dc runtime mounts.

---

## 1.7.11 — 2026-11-28

### Changed
- Replaced the November 2026 magazine PDF (issue #41, "O Cavalo de General Bots") with the v10 revision (34 pages, 5.1 MB). The public URL `/magazine/o-cavalo-de-general-bots-2026-11-41.pdf`, cover and viewer entry are unchanged; only the file and the localized download-size labels (plus the HTML fallback text) were updated.

---

## 1.7.10 — 2026-11-28

### Changed
- Updated the landing footer’s closing phrase in all ten languages.

---

## 1.7.9 — 2026-11-28

### Fixed
- Loaded the theme and language animation worker from the site’s own script so it runs under the production content security policy.

---

## 1.7.8 — 2026-11-28

### Changed
- Restyled the landing language picker with native language names, a selected state, and keyboard navigation.
- Softened the active section indicator with short transitions on desktop and mobile.

---

## 1.7.7 — 2026-11-28

### Changed
- Removed drop shadows from the four Resources presentation modules.

---

## 1.7.6 — 2026-11-28

### Changed
- Refined the landing header with an active section indicator, a Maintainers link, and grouped theme and language controls.
- Added Magazines, Terms, Security, and Responsible AI to the landing footer menu.

### Fixed
- Matched the footer illustration divider to the active theme and restored the black GB logo in light mode.
- Removed links to the inactive Dário Executive Sales website.

---

## 1.7.5 — 2026-11-28

### Fixed
- Matched the landing footer to the design’s three-link row, logo treatment, desktop illustration, and credits.

---

## 1.7.4 — 2026-11-28

### Fixed
- Kept the landing page at the same scroll position when switching theme or language.
- Removed the flare seam from the cogwheel on phones.
- Gave Resources a white surface and dark presentation-card pattern in light mode.
- Matched the footer’s credits and layout to the landing design and grouped the site links below the primary navigation.

---

## 1.7.3 — 2026-11-28

### Changed
- Added the landing design’s ASCII gear transition when switching themes or languages. It respects the system’s reduced-motion preference.

### Fixed
- Localized the hero headline, controls and animated chat across all ten languages. Corrected landing copy and restored the Pragmatismo name.
- Kept the hero card within the viewport at narrow widths.
- Restored the Windows installer link in the landing page’s download controls.

---

## 1.7.2 — 2026-11-27

### Changed
- Replaced the November 2026 magazine PDF (issue #41, "O Cavalo de General Bots") with the v8 revision (34 pages, 3.3 MB). The public URL `/magazine/o-cavalo-de-general-bots-2026-11-41.pdf`, cover and viewer entry are unchanged; only the file and the localized download-size label were updated.

---

## 1.7.1 — 2026-11-27

### Fixed
- All Lite download entry points (header CTA, hero CTA, changelog CTA, Windows platform tile and the platform dropdown) now use the stable alias URL `releases/latest/download/generalbots-gblite-windows-x64.msi` instead of the pinned `gblite-1.0.0` MSI, so CTAs follow the release marked Latest. No strings, i18n keys or layout changed.

---

## 1.7.0 — 2026-11-27

### Added
- New `/responsible-ai/` policy page describing local-first, self-hosted data control, MIT open-source transparency, no telemetry in self-hosted instances and human control over models and agents, with a link to `/security/` for private vulnerability disclosure. No certifications, audit claims or legal-compliance claims are made. Named `data-i18n` keys were added to all ten locale catalogs.
- Visible links to the responsible-AI policy in the homepage footer and in the code-signing, privacy and security page footers; sitemap and deploy smoke test updated with `/responsible-ai/`.

---

## 1.6.2 — 2026-11-27

### Fixed
- All Lite download CTAs now point to the pinned `gblite-1.0.0` Windows MSI
  (`generalbots-gblite-1.0.0-windows-x64.msi`) instead of "Coming soon". The
  header, hero, changelog and the Windows platform tile use named i18n keys in
  all ten locale catalogs; macOS and Linux remain clearly marked as unavailable.

---

## 1.6.1 — 2026-11-27

### Removed
- Availability line "Disponibilidade: Seg a Sex, 9h às 18h (BRT)" from the
  `/contact/` page. Dropped the `auto.133c800f3321` key and the stale, unused
  `contact.availability_mon_fri_9am_6pm_brt` key from all ten locale catalogs and
  from the translation index.

---

## 1.6.0 — 2026-11-27

### Added
- New `/code-signing/` policy page with the exact SignPath attribution sentence,
  generic signing-team roles (owner, authorized signer, manual approver) and a link
  to the privacy policy. Named `data-i18n` keys were added to all ten locale
  catalogs; no personal names or contact details appear on the page.
- Visible links to the code-signing policy in the homepage footer, in the homepage
  `#download` section and in the privacy-page footer; sitemap and deploy smoke test
  updated with `/code-signing/`.

### Fixed
- Renamed the stale `home.trust_agpl` locale key to `home.trust_mit` in every
  catalog; the Russian value now reads `MIT` instead of an auto-translated
  institution name. The remaining AGPL mention in `index.html` is a correct
  third-party attribution for MinIO and is intentionally kept.

---

## 1.5.2 — 2026-11-27

### Fixed
- The homepage x-dc runtime re-renders the header after translations are applied,
  which reset the language combo to Português even on `/en` and other locale URLs.
  `js/i18n.js` now keeps `#gbLang` in sync with the active locale during the apply
  step and when the runtime replaces header nodes, so the combo stays correct.

---

## 1.5.1 — 2026-11-27

### Removed
- "Mantenedores" link from the homepage top navigation. The maintainers section
  and the contact links remain reachable on the page and in the footer.

### Fixed
- Locale URL prefixes now drive the language selector: `/it` opens the site in
  Italian, and every supported prefix (`/pt`, `/en`, `/es`, `/fr`, `/de`, `/ja`,
  `/zh-cn`, `/it`, `/ko`, `/ru`) selects its language in the head detector and in
  `js/i18n.js`. Precedence is `?lang=` → path prefix → saved language → pt, so a
  locale URL always wins over a language remembered from a previous visit.
- Updated all 31 page head detectors together with the shared runtime so the
  selector and the preloaded dictionary always agree before the page is revealed.

---

## 1.5.0 — 2026-11-27

### Added
- Italian (`it`), Korean (`ko`) and Russian (`ru`) to the language selector, the
  head language detector, `js/i18n.js` and the translation dictionaries (site and blog).
- Small loading spinner shown while translations are applied.

### Fixed
- Removed the source-language flash: pages now start hidden via
  `html[data-i18n-loading]` and are revealed only after the dictionary is applied and
  the x-dc runtime has mounted.
- Translated previously missing runtime-interpolated strings such as
  "SUA MÁQUINA VIRTUAL", "Ajustes", "ESCALA", "OPACIDADE", "Sobre" and others.

---

## 1.4.0 — 2026-11-27

### Fixed
- Homepage demo panels no longer get clipped on phones: the chat, oficina, máquina
  and motores mocks now stack vertically below ~700px instead of sitting side by side.
- Verified the live site at 320/360/390/430/600/768/1024/1280px with no horizontal
  page scroll, and confirmed the mobile menu and magazine carousel still work.

---

## 1.3.1 — 2026-11-27

### Fixed
- Every visible string on every page is now routed through the i18n system. All 22
  blog posts had their article bodies, headings, dates and "related" cards hardcoded
  in English; they are now translated in all seven supported languages.
- Section pages (`/contact/`, `/hosting/`, `/privacy/`, `/security/`, `/terms/`,
  `/magazine/`, `/blog/`) and the homepage now translate their previously hardcoded
  labels, buttons, footers, SEO `<title>`/meta descriptions and ARIA labels.
- Added the missing `common.back_home` and `nav.magazine` translation keys and fixed
  the untranslated `common.back_to_blog` value in all language files.
- `i18n.js` now supports attribute translation (`data-i18n-attr`), array values and
  dynamically mounted content (MutationObserver), so x-dc components render in the
  selected language too.

### Added
- `lang/_index.json` maps source strings to i18n keys so text rendered at runtime is
  translated automatically.

---

## 1.3.0 — 2026-11-26

### Changed
- Magazine link is now footer-only; removed from the homepage header navigation.
- November 2026 (#41) is the featured, first slide with a larger cover and heading;
  October 2026 is second. Thumbnail order and slide labels follow the new order.

### Added
- Mobile hamburger button (`#gbMenu`) that opens/closes the homepage navigation,
  with `aria-expanded`, Escape-to-close and close-on-link-click.

---

## 1.2.0 — 2026-11-26

### Added
- Responsive mobile layout rules for the homepage: compact wrapping header with a
  horizontally scrollable nav, and stable `gb-hero-layer` / `gb-hero-cards` hooks.

### Fixed
- Homepage no longer overflows horizontally (was 599px wide at a 390px viewport);
  the hero now flows in the document instead of being clipped above the fold.
- Footer edge overflow clipped on very narrow screens.
- Verified zero horizontal page overflow on every public page at 320, 360, 390, 430,
  600, 768, 1024 and 1280px.

---

## 1.1.0 — 2026-11-26

### Added
- Restored the magazine section from `generalbots/website-preview` at `/magazine/`.
- Second issue: **#41 — Novembro 2026, "O Cavalo de General Bots"** (39-page PDF and
  cover rendered from page 1), alongside **Nº 01 — Outubro 2026**.
- Simple, accessible cover carousel: scroll-snap + swipe, previous/next buttons,
  thumbnail navigation, arrow/Home/End keys, `aria-current`, reduced-motion support.
- PDF reader at `/magazine/viewer.html?issue=2026-10|2026-11` with download link.
- "Revistas" menu item in the main navigation and in the footer of every page.
- `VERSION.md` and an up-to-date `AGENTS.md` with the rule that every change must
  update `VERSION.md`.

### Changed
- Added `/magazine/` and `/magazine/viewer.html` to `sitemap.xml` and to the deploy
  workflow verification step.

---

## 1.0.0 — 2026-11-26

Baseline: static Mantis Design System site (pure HTML/CSS/JS, no build step) with
homepage, blog, legal pages, hosting and theme/i18n support, deployed to production
by the GitHub Actions workflow on every push to `main`.
