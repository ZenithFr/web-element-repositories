---
name: Web Element Repositories
description: Live-verified frontend resource index styled as a parametric engineering specification book.
colors:
  technical-cobalt: "#1D5BD6"
  technical-cobalt-dark: "#1544A6"
  cobalt-wash: "#EDF3FD"
  cobalt-rule: "#BDD2FA"
  cobalt-ink: "#14429E"
  emerald-free: "#0F8B59"
  emerald-tint: "#EBF7F1"
  emerald-rule: "#B7E4CE"
  emerald-ink: "#0A613E"
  amber-freemium: "#B86B00"
  amber-tint: "#FDF4E3"
  amber-rule: "#F2D399"
  amber-ink: "#7A4500"
  coral-paid: "#B42318"
  coral-tint: "#FDF0EF"
  coral-rule: "#F3C2BE"
  coral-ink: "#8C1A11"
  star-amber: "#C47600"
  blueprint-vellum: "#F7F8FA"
  spec-paper: "#FFFFFF"
  vellum-tint: "#EFF2F7"
  drafting-navy: "#0F1F3D"
  specification-slate: "#25334B"
  muted-graphite: "#4B5B75"
  schematic-hairline: "#D8DEE8"
  registration-rule: "#B6C2D4"
  blueprint-night-vellum: "#0B111B"
  night-spec-paper: "#111A28"
  night-tint: "#172233"
  night-navy-ink: "#EDF2FA"
  night-body-ink: "#C9D4E5"
  night-muted-ink: "#8FA1BC"
  night-hairline: "#233146"
  night-registration-rule: "#354866"
  night-cobalt: "#639BFF"
  night-cobalt-hover: "#84B2FF"
  night-cobalt-wash: "#152642"
typography:
  display:
    fontFamily: "Archivo, system-ui, -apple-system, sans-serif"
    fontSize: "1.5rem"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.025em"
  display-mobile:
    fontFamily: "Archivo, system-ui, -apple-system, sans-serif"
    fontSize: "1.2rem"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Archivo, system-ui, -apple-system, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  base:
    fontFamily: "Public Sans, system-ui, -apple-system, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.5
  title:
    fontFamily: "Public Sans, system-ui, -apple-system, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 600
    lineHeight: 1.5
  body:
    fontFamily: "Public Sans, system-ui, -apple-system, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.48
  compact:
    fontFamily: "Public Sans, system-ui, -apple-system, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 500
    lineHeight: 1.4
  label:
    fontFamily: "JetBrains Mono, ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "0.75rem"
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: "0.02em"
rounded:
  track: "2px"
  badge: "3px"
  sm: "4px"
  full: "50%"
spacing:
  xs: "0.375rem"
  sm: "0.5rem"
  md: "0.75rem"
  lg: "1rem"
  xl: "1.5rem"
  2xl: "2.5rem"
components:
  button-primary:
    backgroundColor: "{colors.technical-cobalt}"
    textColor: "{colors.spec-paper}"
    rounded: "{rounded.sm}"
    padding: "0.35rem 0.7rem"
  button-primary-hover:
    backgroundColor: "{colors.technical-cobalt-dark}"
    textColor: "{colors.spec-paper}"
  button-secondary:
    backgroundColor: "{colors.spec-paper}"
    textColor: "{colors.drafting-navy}"
    rounded: "{rounded.sm}"
    padding: "0.35rem 0.7rem"
  action-button:
    backgroundColor: "{colors.spec-paper}"
    textColor: "{colors.specification-slate}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "0 0.45rem"
    height: "30px"
  action-button-copied:
    backgroundColor: "{colors.emerald-tint}"
    textColor: "{colors.emerald-ink}"
    rounded: "{rounded.sm}"
  filter-pill:
    backgroundColor: "{colors.spec-paper}"
    textColor: "{colors.specification-slate}"
    rounded: "{rounded.sm}"
    padding: "0 0.625rem"
    height: "30px"
  filter-pill-active:
    backgroundColor: "{colors.drafting-navy}"
    textColor: "{colors.spec-paper}"
    rounded: "{rounded.sm}"
  filter-pill-featured-active:
    backgroundColor: "{colors.technical-cobalt}"
    textColor: "{colors.spec-paper}"
    rounded: "{rounded.sm}"
  search-input:
    backgroundColor: "{colors.blueprint-vellum}"
    textColor: "{colors.drafting-navy}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "0 3.2rem 0 2.05rem"
    height: "36px"
  pricing-badge-free:
    backgroundColor: "{colors.emerald-tint}"
    textColor: "{colors.emerald-ink}"
    rounded: "{rounded.badge}"
    padding: "0.22rem 0.52rem"
  pricing-badge-mostly:
    backgroundColor: "{colors.cobalt-wash}"
    textColor: "{colors.cobalt-ink}"
    rounded: "{rounded.badge}"
    padding: "0.22rem 0.52rem"
  pricing-badge-freemium:
    backgroundColor: "{colors.amber-tint}"
    textColor: "{colors.amber-ink}"
    rounded: "{rounded.badge}"
    padding: "0.22rem 0.52rem"
  pricing-badge-paid:
    backgroundColor: "{colors.coral-tint}"
    textColor: "{colors.coral-ink}"
    rounded: "{rounded.badge}"
    padding: "0.22rem 0.52rem"
  spec-section-card:
    backgroundColor: "{colors.spec-paper}"
    textColor: "{colors.drafting-navy}"
    rounded: "{rounded.sm}"
  nav-rail-item:
    backgroundColor: "transparent"
    textColor: "{colors.specification-slate}"
    rounded: "{rounded.sm}"
    padding: "0.28rem 0.5rem"
  nav-rail-item-active:
    backgroundColor: "{colors.spec-paper}"
    textColor: "{colors.technical-cobalt-dark}"
    rounded: "{rounded.sm}"
  foldout-summary-band:
    backgroundColor: "{colors.spec-paper}"
    textColor: "{colors.drafting-navy}"
    rounded: "{rounded.sm}"
    padding: "0.45rem 0.9rem"
---

# Design System: Web Element Repositories

## Overview

**Creative North Star: "Parametric Spec Book"**

Web Element Repositories documents frontend libraries, generators, icon packs, and inspiration archives with the rigor of an electronic component datasheet. A cool blueprint vellum canvas grounds crisp white specification sheets bounded by 1px hairline rules, tabular monospace part identifiers (`PART 01-01`), and a vertical 20-channel schematic bus rail pinned directly onto the drafting plane.

Density is intentionally high and scannable so engineers can locate, verify, and launch tools without wading through marketing chrome. The system explicitly rejects generic glassmorphic pill-card grids, ambient drop shadows, decorative gradients, and vague "free" labels in favor of flat keyline containment, honest four-tier pricing badges, dual light ("Blueprint Vellum") and dark ("Blueprint Night") polarities, and detented mechanical state changes (`140ms cubic-bezier(0.22, 1, 0.36, 1)`).

**Key Characteristics:**
- Blueprint vellum ground (`#F7F8FA`) layered strictly beneath crisp white specification paper (`#FFFFFF`) without drop shadows.
- Razor-sharp `1px` hairline borders (`#D8DEE8`) and `4px` rectilinear corners across masthead, summary drawer, and category ledgers.
- Self-hosted grotesque display headings (`Archivo`), high-legibility UI body text (`Public Sans`), and tabular monospace codes (`JetBrains Mono`).
- Semantic four-tier pricing signals pairing `7px` status dots with tinted badges and high-contrast ink (`#0A613E`, `#14429E`, `#7A4500`, `#8C1A11`).
- Interactive 20-channel schematic category rail with a sliding `12px` cobalt bus pin and a collapsible fold-out telemetry index.

## Colors

A disciplined light engineering palette pairing cool drafting neutrals with technical cobalt interactions and four high-contrast semantic pricing families.

### Primary
- **Technical Cobalt** (`#1D5BD6`): Focus rings, category icons, active Top Picks toggle fill, active mobile discipline chips, active quick-jump chips, sliding rail pin, mostly-free tier dot, and primary empty-state reset button.
- **Technical Cobalt Dark** (`#1544A6`): Hover state for primary buttons and row action buttons, active desktop rail label text, and the fold-out index action hint.
- **Cobalt Wash** (`#EDF3FD`): Subtle highlight surface for the active filter banner, quick-jump chip hover state, row action hover state, and mostly-free pricing badge background.
- **Cobalt Rule** (`#BDD2FA`): Keyline border framing the active filter banner, active desktop rail item, and mostly-free pricing badge.
- **Cobalt Ink** (`#14429E`): High-contrast text inside mostly-free pricing badges.

### Secondary
- **Emerald Free** (`#0F8B59`): Verification dot in the masthead `REV` stamp, `Fully free` tier indicator dot, and the free-tier telemetry segment.
- **Emerald Tint** (`#EBF7F1`): Background wash for `Fully free` pricing badges and inline `OK` URL-copied button confirmations.
- **Emerald Rule** (`#B7E4CE`): `1px` border framing `Fully free` badges and copied action buttons.
- **Emerald Ink** (`#0A613E`): High-contrast text inside `Fully free` badges and copied action buttons.
- **Amber Freemium** (`#B86B00`): Indicator dot and telemetry bar segment for `Paid with free` (`Freemium`) entries.
- **Amber Tint** (`#FDF4E3`): Background wash for `Freemium` pricing badges.
- **Amber Rule** (`#F2D399`): `1px` border framing `Freemium` pricing badges.
- **Amber Ink** (`#7A4500`): High-contrast text inside `Freemium` pricing badges.
- **Coral Paid** (`#B42318`): Indicator dot and telemetry bar segment for `Fully paid or mostly paid` (`Paid`) entries.
- **Coral Tint** (`#FDF0EF`): Background wash for `Paid` pricing badges.
- **Coral Rule** (`#F3C2BE`): `1px` border framing `Paid` pricing badges.
- **Coral Ink** (`#8C1A11`): High-contrast text inside `Paid` pricing badges.
- **Star Amber** (`#C47600`): Inline vector star indicator for category top-5 picks in rows and inside the inactive Top Picks filter switch.

### Neutral
- **Blueprint Vellum** (`#F7F8FA`): Page canvas ground, table column header band, search field resting fill, quick-jump drawer grid well, and schematic rail pin knockout border.
- **Spec Paper** (`#FFFFFF`): Sticky masthead, specification category sheets, collapsible summary band, resting filter pills, action buttons, and active desktop rail items.
- **Vellum Tint** (`#EFF2F7`): Audit stamp backing, segmented telemetry track background, and resting hover fills for secondary buttons and clear triggers.
- **Drafting Navy** (`#0F1F3D`): Primary headings, repository link titles, active pricing filter pill fill, category code badges, and high-contrast skip link backing.
- **Specification Slate** (`#25334B`): Body specification copy, filter pill text, resting action button icons, and desktop rail labels.
- **Muted Graphite** (`#4B5B75`): Category summaries, part codes, repository hostnames, column headers, footer metadata, and result counters.
- **Schematic Hairline** (`#D8DEE8`): Universal `1px` keyline rule separating masthead regions, category boxes, table rows, buttons, and inputs.
- **Registration Rule** (`#B6C2D4`): Stronger `1px` hover borders, reset button borders, scrollbar thumbs, and the `2px` vertical schematic bus line.

### Blueprint Night Dark Surface (`[data-theme="dark"]`)
For low-light engineers and OS dark-mode preferences (`prefers-color-scheme: dark` with synchronous first-paint detection and explicit masthead `#theme-toggle` saved to `localStorage["wer-theme"]`), the system shifts polarities without softening borders or contrast:
- **Ground & Sheet:** `#0B111B` (`--bg-vellum`) nocturnal blueprint ground beneath `#111A28` (`--bg-paper`) elevated sheets, with `#172233` (`--bg-tint`), `#233146` (`--rule-hairline`), and `#354866` (`--rule-strong`).
- **Ink & Accents:** `#EDF2FA` (`--ink-navy`), `#C9D4E5` (`--ink-body`), `#8FA1BC` (`--ink-muted`), `#639BFF` (`--accent-cobalt`), `#84B2FF` (`--accent-cobalt-dark`), and `#152642` (`--accent-cobalt-tint`), while primary CTA fills retain `#1D5BD6` (`#FFFFFF` ink, `5.97:1`) and active pricing filter pills invert to `#EDF2FA` (`#0B111B` ink, `16.83:1`).
- **Semantic Tiers:** Illuminated `>= 8.7:1` ink/surface pairs — Free (`#6EE7B7` on `#0D2920`), Mostly free (`#93C5FD` on `#112340`), Freemium (`#FCD34D` on `#2A1E0A`), and Paid (`#FCA5A5` on `#2E1315`), with `#F5B041` top-pick stars.

### Named Rules
**The Blueprint Plane Separation Rule.** Keep the outer page and right-hand category rail on Blueprint Vellum (`#F7F8FA` light / `#0B111B` dark) and reserve Spec Paper (`#FFFFFF` light / `#111A28` dark) strictly for bounded specification sheets, the sticky masthead, and interactive controls so foreground surfaces read cleanly without shadows.

**The Honest Tier Signal Rule.** Reserve Emerald (`#0F8B59`), Cobalt (`#1D5BD6`), Amber (`#B86B00`), and Coral (`#B42318`) solely for pricing tiers and verification stamps, always pairing indicator dots with explicit tier text and accessible ink (`#0A613E`, `#14429E`, `#7A4500`, `#8C1A11`).

## Typography

**Display Font:** Archivo (self-hosted WOFF2 weights 600–700, fallback `system-ui, -apple-system, sans-serif`)
**Body Font:** Public Sans (self-hosted WOFF2 weights 400–600, fallback `system-ui, -apple-system, sans-serif`)
**Label/Mono Font:** JetBrains Mono (self-hosted WOFF2 weights 400–600, fallback `ui-monospace, SFMono-Regular, Menlo, monospace`)

**Character:** Compact technical grotesque headings give section headers and the masthead crisp engineering authority, paired with open, neutral sans-serif descriptions and tabular monospace part codes for rapid datasheet scanning.

### Hierarchy
- **Display** (`700`, `1.5rem` / `24px` desktop; `1.2rem` / `19.2px` at `<= 680px`, `1.1` line-height, `-0.025em` tracking): Masthead site title (`Archivo`).
- **Headline** (`700`, `1.125rem` / `18px`, `1.25` line-height, `-0.015em` tracking, `text-wrap: balance`): Category section titles and empty-state heading (`Archivo`).
- **Title** (`600`, `0.9375rem` / `15px`, `1.5` inherited line-height): Repository link names inside specification rows (`Public Sans`).
- **Body** (`400`, `0.875rem` / `14px`, `1.48` line-height; section summaries capped at `68ch`): Specification descriptions, search input text, and active-filter banner copy (`Public Sans`). Compact UI control labels (`.filter-pill`, `.rail-btn`, `.quick-jump-chip`, `.reset-btn`, `.repo-link`, `.site-footer`) step down to `0.8125rem` (`13px`) at weight `500` (or `400` in footer and resting rail links).
- **Label** (`500`–`600`, `0.75rem` / `12px`, `0.02em`–`0.05em` letter-spacing): Monospace `PART XX-YY` stamps, category channel badges (`01`–`20`), verification metadata, table column headers (`PART ID`, `REPOSITORY`, `SPECIFICATION`, `PRICING`, `ACTION`), host domains, `/` keyboard shortcut badge, and action button feedback (`JetBrains Mono`), alongside `600`-weight `0.75rem` (`12px`) sans-serif pricing badges.

### Named Rules
**The Tabular Registration Rule.** Apply `JetBrains Mono` with `font-variant-numeric: tabular-nums` on every part number, channel code, verification counter, and live filter count so columns align vertically and counts never shift layout width during typing or filtering.

## Layout

The interface runs inside a centered `1480px` maximum-width drafting shell (`padding: 0.85rem 1.5rem 2.5rem` workspace; `0.72rem 1.5rem 0.62rem` masthead). Below the sticky masthead (`top: 0`, `z-index: 40`), a compact collapsible summary band spans the full workspace width, followed by an asymmetric two-column grid (`grid-template-columns: minmax(0, 1fr) 292px; gap: 1.4rem`) pairing the primary specification ledger with the sticky `top: 7.15rem` schematic category rail.

Inside each category sheet, `.spec-table-head` and `.spec-row` share an aligned five-column track definition (`100px minmax(195px, 1.05fr) minmax(240px, 2.15fr) 156px 92px; gap: 0.75rem`) with `0.72rem 1.1rem` row padding and `1.35rem` vertical gaps between category sheets. Quick-jump discipline chips inside the fold-out drawer render in a `4`-column grid (`gap: 0.45rem`, `0.85rem` padding).

Responsive breakpoints adapt density without hiding core lookup controls:
- **Compact Desktop (`<= 1180px`):** Rail narrows to `252px` (`gap: 1rem`), table tracks compress to `88px minmax(170px, 1fr) minmax(200px, 1.8fr) 138px 82px` (`gap: 0.6rem`, `0.9rem` side padding), and the quick-jump grid shifts to `3` columns.
- **Rail Collapse (`<= 920px`):** Workspace collapses to `1` column, hiding the sticky right schematic rail in favor of a horizontally scrollable `.mobile-rail` chip strip with a `36px` right-edge fade mask, while the quick-jump grid drops to `2` columns.
- **Mobile Stack (`<= 680px`):** Outer horizontal gutters tighten to `0.9rem`, the masthead unsticks (`position: static`), the search field spans `100%` without the `/` keycap hint, the telemetry bar hides while preserving the `20-CRAFT INDEX` fold-out toggle, quick-jump chips stack to `1` column, table column headers hide, and each `.spec-row` reorganizes into a two-column named grid (`"part pricing" / "repo repo" / "desc desc" / "actions actions"`) with `34px`-tall touch action buttons.

### Named Rules
**The Foreground Ledger Priority Rule.** Give the five-column specification ledger the flexible `minmax(0, 1fr)` main track and anchor the `292px` schematic rail directly onto Blueprint Vellum (`#F7F8FA`) without an enclosing card container so the rail acts as a drafting index rather than a competing panel.

## Elevation & Depth

This system uses **no drop shadows**. Depth and containment are communicated strictly through flat tonal separation between `#F7F8FA` blueprint vellum and `#FFFFFF` spec paper, reinforced by `1px solid #D8DEE8` hairline keylines and subtle surface tints (`#EFF2F7`, `#EDF3FD`). Focus states use sharp `2px solid #1D5BD6` outlines (`outline-offset: 2px`, or `1px` on `.search-field:focus-within`) rather than blurred glows.

### Shadow Vocabulary
- **Flat At Rest** (`box-shadow: none`): All cards, masthead bars, rows, buttons, badges, and drawers rely exclusively on surface value contrast and `1px` borders.
- **Active Dot Isolation Ring** (`box-shadow: 0 0 0 1.5px rgba(255, 255, 255, 0.85)`): Applied only to `.tier-dot` inside an active dark `.filter-pill` so colored tier dots remain crisp against `#0F1F3D`.
- **Rail Pin Halo** (`box-shadow: 0 0 0 1.5px #1D5BD6`): Concentric outer cobalt ring around the `12px` `.rail-pin-indicator` (separated by a `2px solid #F7F8FA` inner knockout border).

### Named Rules
**The Zero-Shadow Sheet Rule.** Never apply drop shadows to specification sheets, rows, popovers, or controls; separate planes with `#FFFFFF` paper against `#F7F8FA` vellum, `1px` `#D8DEE8` rules, and `1.5px` concentric registration rings only where a dot or pin needs crisp edge separation.

## Shapes

Form language is crisp, rectilinear, and drafting-bench precise. Containers, buttons, inputs, filter pills, and active rail items share a `4px` (`--radius-sm`) corner radius, stepping down to `3px` on compact inline stamps (`.spec-code-badge`, `.spec-section-meta`, `.pricing-badge`, `.search-kbd`, `.search-clear`, inline `<code>` tags) and `2px` on both `.telemetry-bar` and `.rail-bus-line`. Full `50%` circles are restricted solely to `7px` status dots and the `12px` sliding schematic bus pin.

### Named Rules
**The Mechanical Keyline Rule.** Keep every box, button, badge, and input within `2px`–`4px` corners and `1px` hairline borders; never introduce pill (`9999px`) cards or rounded blob chips that dilute the datasheet silhouette.

## Components

Interactive transitions share the detented mechanical easing `--ease-detent` (`cubic-bezier(0.22, 1, 0.36, 1)`) across `120ms` row shifts, `140ms` button/input states, `160ms` rail pin glides, `180ms` chevron rotation, and `200ms` drawer expansion, collapsing to `0.01ms` under `prefers-reduced-motion: reduce`.

### Buttons
Crisp rectangular controls with `4px` corners and clear active/hover detents.
- **Shape:** `4px` radius (`--radius-sm`), `1px` border.
- **Primary (`.reset-btn--primary`):** Solid `#1D5BD6` fill, `#1D5BD6` border, `#FFFFFF` `0.8125rem` (`500` weight) text, `0.35rem 0.7rem` padding; shifts to `#1544A6` on hover.
- **Hover / Focus:** `140ms var(--ease-detent)` background/border transition; `2px solid #1D5BD6` (`outline-offset: 2px`) on `:focus-visible`.
- **Secondary & Row Actions:** Outlined `#FFFFFF` paper buttons (`.reset-btn`, `.repo-link` at `36px` height, `0 0.7rem` padding). Compact row `.action-btn` controls (`30px` height/min-width desktop, `34px` on mobile, `JetBrains Mono` `0.75rem`) shift to `#EDF3FD` fill, `#1D5BD6` border, and `#1544A6` ink on hover, then switch to `#EBF7F1` fill, `#B7E4CE` border, and `#0A613E` ink with a checkmark + `OK` label for `1400ms` after copying a URL.

### Chips
Compact status indicators and toggles grounded in semantic pricing colors.
- **Filter Pills (`.filter-pill`):** `30px` height (`28px` on mobile), `0 0.625rem` padding, `4px` radius, `#FFFFFF` fill, `1px solid #D8DEE8`, `0.8125rem` (`500`) text with `7px` tier dot and `0.75rem` tabular count. Active pricing pills invert to `#0F1F3D` fill (`#FFFFFF` text) with a `1.5px` white dot ring; active `#featured-toggle` shifts to `#1D5BD6` fill with a white star.
- **Pricing Badges (`.pricing-badge`):** Non-interactive `3px`-radius tags (`0.22rem 0.52rem` padding, `0.75rem` weight `600`) pairing a `7px` dot with semantic tint, border, and ink (`Fully free`, `Mostly free`, `Freemium`, `Paid`).
- **Quick-Jump Discipline Chips (`.quick-jump-chip`):** Paper tiles (`0.45rem 0.65rem` padding, `4px` radius) displaying monospace code, truncated craft name, and count; hover switches to `#EDF3FD` / `#1D5BD6`, active fills `#1D5BD6` with `#FFFFFF` text.

### Cards / Containers
Flat paper datasheet sheets ruled into structured rows.
- **Corner Style:** `4px` (`--radius-sm`) with `overflow: hidden` on `.spec-section`.
- **Background:** `#FFFFFF` (`--bg-paper`) over `#F7F8FA` ground.
- **Shadow Strategy:** None (`box-shadow: none`).
- **Border:** `1px solid #D8DEE8`, with `1px solid #D8DEE8` internal dividers between section header, `#F7F8FA` `.spec-table-head`, and each `.spec-row`.
- **Internal Padding:** `0.95rem 1.1rem` section header (`0.75rem 0.9rem` mobile), `0.48rem 1.1rem` column head, `0.72rem 1.1rem` rows (`0.72rem 0.9rem` mobile), `3.25rem 1.5rem` centered empty state.

### Inputs / Fields
Keyboard-first search field anchored inside the masthead.
- **Style:** `36px`-tall input inside a `#F7F8FA` container (`1px solid #D8DEE8`, `4px` radius, `flex: 0 1 360px`, `min-width: 210px`), left `15px` search SVG, right inline clear button (shown when populated), and `/` `kbd` shortcut badge (`3px` radius, `#FFFFFF` fill).
- **Focus:** `:focus-within` shifts container to `#FFFFFF` paper with `#1D5BD6` border and a `2px solid #1D5BD6` outer ring (`outline-offset: 1px`).

### Navigation
Sticky masthead controls paired with a synchronized desktop bus rail and mobile chip strip.
- **Masthead (`.masthead`):** Sticky `#FFFFFF` header (`border-bottom: 1px solid #D8DEE8`, `z-index: 40`) housing the `28px` schematic mark, `Archivo` H1, `REV` audit stamp, search input, GitHub/MIT links, filter bar, and live result summary; unsticks below `680px`.
- **Schematic Rail (`.schematic-rail`):** Sticky (`top: 7.15rem`) list on `#F7F8FA` vellum (`max-height: calc(100vh - 10.5rem)`) beside a `2px` `#B6C2D4` bus line and an animated `12px` `#1D5BD6` pin tracking the active channel; `.rail-btn` rows (`0.28rem 0.5rem` padding, `0.8125rem`) show soft `rgba(255, 255, 255, 0.65)` scroll-spy highlight when unfiltered, solid `#FFFFFF` + `#BDD2FA` border + `#1544A6` weight `600` when active, and `0.45` opacity when zero-count dimmed.
- **Mobile Rail (`.mobile-rail`):** Shown at `<= 920px` as a horizontal snap-scroll strip of `32px`-tall `4px`-radius chips (active `#1D5BD6` fill).

### Signature Component: Parametric Specification Ledger & Fold-Out Telemetry Band
The `#summary-band` (`border-radius: 4px`, `1px solid #D8DEE8`) pins a compact `20-CRAFT INDEX` bar above the ledger with a `6px`-tall 4-segment pricing distribution meter and an expanding CSS grid-row drawer (`grid-template-rows: 0fr` to `1fr` over `200ms`) revealing quick-jump channels. Below it, each `.spec-section` renders a dark `#0F1F3D` channel code badge (`01`–`20`), `18px` discipline SVG icon in `#1D5BD6`, `Archivo` heading, `VERIFIED` entry badge, and hairline-ruled rows (`PART XX-YY`, optional amber star, repository title + mono host, description, pricing chip, and copy/open actions).

## Do's and Don'ts

### Do:
- **Do** separate blueprint ground (`#F7F8FA`) from datasheet containers (`#FFFFFF`) using `1px solid #D8DEE8` rules and zero drop shadows.
- **Do** format every part number (`PART 01-01`), category index code (`01`–`20`), and live count in `JetBrains Mono` with `font-variant-numeric: tabular-nums`.
- **Do** load all headings, body copy, and monospace labels from the self-hosted `Archivo`, `Public Sans`, and `JetBrains Mono` WOFF2 font files.
- **Do** keep every pricing badge paired with its `7px` status dot, semantic background tint, border, and high-contrast ink (`#0A613E`, `#14429E`, `#7A4500`, `#8C1A11`).
- **Do** preserve `140ms cubic-bezier(0.22, 1, 0.36, 1)` detented transitions and snap transitions to `0.01ms` under `prefers-reduced-motion: reduce`.

### Don't:
- **Don't** replace hairline specification rows with rounded pill-card grids or ambient `box-shadow` elevations; keep dark mode true to flat keylined **Blueprint Night** surfaces (`#0B111B` / `#111A28`).
- **Don't** wrap the right-hand 20-channel schematic rail inside a bordered white card; let it sit directly on Blueprint Vellum (`#F7F8FA`) alongside its `2px` bus track.
- **Don't** introduce emoji or Unicode symbol glyphs where inline `1.5px`-stroke vector SVGs belong (`CATEGORY_PATHS`, stars, copy/visit icons).
- **Don't** fall back to unstyled `system-ui` or external font CDNs on new or ancillary pages when self-hosted `Archivo`, `Public Sans`, and `JetBrains Mono` exist locally.
- **Don't** invent decorative gradient washes, marketing eyebrows above headings, or unverified counter numbers outside the shared JSON catalog.
