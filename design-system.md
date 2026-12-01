# Legora — Style Reference
> Editorial law journal on warm cream

**Theme:** light

Source measurements are normalized; roles and recommendations are interpreted. Font summary lists are independent, not paired by position. HTML examples are reconstructions, not source components.

Legora reads like an editorial legal journal printed on warm cream paper: a near-monochrome canvas of ivory and ink, whisper-weight serif headlines at 88px, and a body set in a humanist grotesk that feels more like column text than UI copy. The brand signals authority through restraint — no chromatic accents, no decorative gradients, no colored CTAs — instead relying on a single solid-black button as the only piece of high-contrast furniture on otherwise quiet pages. Surfaces are separated by the thinnest possible rules and faint tinted washes (a barely-there sage, a barely-there slate-blue) rather than shadows or elevation. Photography arrives as one cinematic, full-bleed still per page; everything else is typographic and product-screenshot driven, with product surfaces rendered in muted pastel blocks that act as visual breathing room between dense legal copy.

## Tokens — Colors

| Name | Value | Token | Role |
|------|-------|-------|------|
| Parchment | `#fefefc` | `--color-parchment` | Page canvas, card surfaces, light-section backgrounds — a warm ivory that reads as paper, not screen |
| Ink | `#000000` | `--color-ink` | Dark borders and separators for elevated surfaces and inverted UI. Do not promote it to the primary CTA color |
| Graphite | `#0a0a0a` | `--color-graphite` | Body text, heading strokes, dark surface accents — near-black used wherever ink is too harsh |
| Smoke | `#6b6b6b` | `--color-smoke` | Secondary body copy, subdued borders, caption-level metadata |
| Iron | `#444444` | `--color-iron` | Tertiary text and dividers between smoke and graphite |
| Verdigris Wash | `#ebf5ed` | `--color-verdigris-wash` | Light neutral action fill for buttons on dark surfaces. |
| Slate Mist | `#bdd4f0` | `--color-slate-mist` | Soft card surface tint for product preview panels and link highlights — a desaturated cool blue that lives in the background, never the foreground |
| Pewter Haze | `#98a7aa` | `--color-pewter-haze` | Muted placeholder tint on empty illustration frames and disabled control fills |

## Tokens — Typography

### sans-serif — sans-serif — detected in extracted data but not described by AI · `--font-sans-serif`
- **Weights:** 400
- **Sizes:** 12px
- **Line height:** 1.2
- **Role:** sans-serif — detected in extracted data but not described by AI

### Rhymes Display — Display headlines and hero serif. The whisper-weight 300 cut at 88px is the signature move — most legal-tech sites shout in bold sans, Legora murmurs in light serif. The tight -0.02em tracking pulls letters together so the display reads as one continuous voice, not as individual glyphs. · `--font-rhymes-display`
- **Substitute:** Playfair Display (weight 400, 80px appears as a fallback in the data) or Cormorant Garamond Light
- **Weights:** 300
- **Sizes:** 24px, 32px, 88px
- **Line height:** 0.95-1.10
- **Letter spacing:** -0.02em at 88px, -0.01em at 32px and 24px
- **OpenType features:** `"blwf", "cv03", "cv04", "cv09", "cv11" on`
- **Role:** Display headlines and hero serif. The whisper-weight 300 cut at 88px is the signature move — most legal-tech sites shout in bold sans, Legora murmurs in light serif. The tight -0.02em tracking pulls letters together so the display reads as one continuous voice, not as individual glyphs.

### Suisse Int'l — Primary body and UI text. The 450-book weight at 16px with -0.01em tracking is the workhorse — a humanist sans tuned for long-form legal copy. The 500-medium cut at 13px is reserved for input values and small emphasis labels. The negative leading (0.80) on small sizes tightens tight UI like eyebrow labels and tags. · `--font-suisse-intl`
- **Substitute:** Inter (weight 400-500) or Söhne
- **Weights:** 450, 500
- **Sizes:** 
- **Line height:** 0.80-1.30
- **Letter spacing:** -0.01em at 14-16px, +0.01em at 11px
- **OpenType features:** `"blwf", "cv03", "cv04", "cv09", "cv11" on`
- **Role:** Primary body and UI text. The 450-book weight at 16px with -0.01em tracking is the workhorse — a humanist sans tuned for long-form legal copy. The 500-medium cut at 13px is reserved for input values and small emphasis labels. The negative leading (0.80) on small sizes tightens tight UI like eyebrow labels and tags.

### Aktiv Grotesk VF — Section subheads and longer body paragraphs where a slightly more neutral grotesk reads cleaner than Suisse Int'l's warmth · `--font-aktiv-grotesk-vf`
- **Substitute:** Inter or Söhne
- **Weights:** 400
- **Sizes:** 15px, 20px
- **Line height:** 1.30
- **OpenType features:** `"blwf", "cv03", "cv04", "cv09", "cv11" on`
- **Role:** Section subheads and longer body paragraphs where a slightly more neutral grotesk reads cleaner than Suisse Int'l's warmth

### Suisse Intl Book — Suisse Intl Book — detected in extracted data but not described by AI · `--font-suisse-intl-book`
- **Weights:** 450
- **Sizes:** 11px, 13px, 14px, 16px
- **Line height:** 0.8, 1.25, 1.3
- **Letter spacing:** -0.01, 0.01
- **OpenType features:** `"blwf", "cv03", "cv04", "cv09", "cv11"`
- **Role:** Suisse Intl Book — detected in extracted data but not described by AI

### Playfair Display — Playfair Display — detected in extracted data but not described by AI · `--font-playfair-display`
- **Weights:** 400
- **Sizes:** 80px
- **Line height:** 1
- **Letter spacing:** -0.02
- **Role:** Playfair Display — detected in extracted data but not described by AI

### Inter — Inter — detected in extracted data but not described by AI · `--font-inter`
- **Weights:** 400
- **Sizes:** 12px
- **Line height:** 1.2
- **Role:** Inter — detected in extracted data but not described by AI

### Suisse Intl Medium — Suisse Intl Medium — detected in extracted data but not described by AI · `--font-suisse-intl-medium`
- **Weights:** 500
- **Sizes:** 13px
- **Line height:** 1
- **Role:** Suisse Intl Medium — detected in extracted data but not described by AI

### Type Scale

| Role | Family | Weight | Size | Line Height | Letter Spacing | Token |
|------|--------|--------|------|-------------|----------------|-------|
| caption | — | — | 11px | 0.8 | 0.1px | `--text-caption` |
| heading-sm | — | — | 20px | 1.3 | 0px | `--text-heading-sm` |
| heading | — | — | 32px | 1.1 | -0.32px | `--text-heading` |
| display | — | — | 88px | 0.95 | -1.76px | `--text-display` |

## Tokens — Spacing & Shapes

**Density:** compact

### Spacing Scale

| Name | Value | Token |
|------|-------|-------|
| 4 | 4px | `--spacing-4` |
| 6 | 6px | `--spacing-6` |
| 8 | 8px | `--spacing-8` |
| 10 | 10px | `--spacing-10` |
| 12 | 12px | `--spacing-12` |
| 16 | 16px | `--spacing-16` |
| 20 | 20px | `--spacing-20` |
| 24 | 24px | `--spacing-24` |
| 32 | 32px | `--spacing-32` |
| 36 | 36px | `--spacing-36` |
| 40 | 40px | `--spacing-40` |
| 48 | 48px | `--spacing-48` |
| 56 | 56px | `--spacing-56` |
| 64 | 64px | `--spacing-64` |
| 80 | 80px | `--spacing-80` |
| 160 | 160px | `--spacing-160` |

### Border Radius

| Element | Value |
|---------|-------|
| tags | 2px |
| cards | 8px |
| inputs | 8px |
| buttons | 2px |

### Layout

- **Page max-width:** 1200px
- **Section gap:** 80px
- **Card padding:** 24px
- **Element gap:** 10px

## Components

### Solid Black Button
**Role:** Primary call to action

Filled #000000 background, #fefefc text, 2px corner radius, 10px vertical / 24px horizontal padding, Suisse Int'l 450 at 14px, -0.14px tracking. Used sparingly — one per viewport maximum. Hover: lifts to a faint outline or inverts to white-on-black border.

### Ghost Outline Button
**Role:** Secondary action

Transparent background, 1px #0a0a0a border, #0a0a0a text, 2px radius, 10/24 padding, same type as the solid variant. Pairs directly with the solid button when two actions are needed (e.g. 'Learn more' beside 'Book a demo').

### Editorial Headline Block
**Role:** Hero and section display copy

Rhymes Display 300 at 88px, line-height 0.95, -1.76px tracking, set in #0a0a0a on parchment. The hairline weight plus tight tracking produces a near-continuous voice — design rule is to never break a display headline across more than two lines.

### Cinematic Hero Panel
**Role:** Full-bleed opening section

Edge-to-edge dark photographic image with a centered display headline overlay in #fefefc at 88px. No gradient veil — the dark photo itself provides contrast for the white serif. Headline sits in the lower third.

### Partner Logo Bar
**Role:** Social proof strip

Single horizontal row of monochrome wordmark logos on parchment, no separators, no card chrome. Logos rendered in #0a0a0a at uniform 60-70% opacity for quiet hierarchy.

### Feature Card (Pastel Surface)
**Role:** Product capability highlight

Full-bleed tinted card using one of the accent washes (#ebf5ed, #bdd4f0, or #cbcbca) as the card surface, no border, no shadow, no internal padding — the product UI screenshot inside is allowed to bleed to the card edge. Heading sits below the card in 24-32px serif.

### Two-Column Text+Image Feature
**Role:** Body content section

Asymmetric split: ~55% image / ~45% text, max-width 1200px, gap 48-64px. Image side is either a pastel-tinted product card or a dark photographic still. Text side opens with a 13px uppercase eyebrow label in #6b6b6b, then 32px serif heading, then 16px body.

### Cookie Banner
**Role:** Persistent consent card

Fixed bottom-right card, 8px radius, white (#fefefc) fill with 1px #0a0a0a hairline border. Body copy at 13px Suisse Int'l 450, single 'Okay' action as a solid black button at 2px radius. Padding 16px internal.

### Top Navigation Bar
**Role:** Global header

Sits over the dark hero as black-filled with white wordmark and white nav links, then transitions to parchment with dark text on scroll. Center cluster of five primary nav items, right-aligned 'Book a demo' as a solid black pill.

### Input Field
**Role:** Form input

1px #0a0a0a border, 8px radius, 12px vertical / 14px horizontal padding, placeholder in #98a7aa Pewter Haze, value text in Suisse Int'l Medium 500 at 13px. Focus state swaps border to #ebf5ed Verdigris Wash for a calm, in-brand halo.

### Eyebrow Label
**Role:** Section identifier

Uppercase or small-caps tracking +0.01em at 11-13px in #6b6b6b Smoke, set tight against the heading it introduces with 8-10px gap. Mirrors the editorial 'kicker' convention from print magazines.

## Do's and Don'ts

### Do
- Use the Rhymes Display 300 cut at 88px for any page-opening or section-opening headline — the whisper weight is the brand's signature and must not be replaced with a bold sans.
- Set body copy in Suisse Int'l 450 at 14-16px with -0.01em tracking; do not substitute a neutral system font at body sizes.
- Use the solid black button (#000000 fill, #fefefc text) as the only primary action per viewport; pair it with the ghost outline variant when a second action is necessary.
- Keep the canvas at #fefefc Parchment and let the page breathe with 80px section gaps — do not introduce white #ffffff, it will read as clinical.
- Use the accent washes (#ebf5ed, #bdd4f0) as full-bleed card surfaces, not as small chips or buttons.
- Render partner and client logos as monochrome #0a0a0a at 60-70% opacity; never display them in their native brand colors.
- Reserve the full-bleed dark cinematic photo treatment for hero sections only — body content must live on parchment.

### Don't
- Do not introduce chromatic brand colors (saturated red, blue, green) — the system is deliberately near-monochrome and a single vivid color will break the editorial register.
- Do not use bold or semibold weights for display headlines; the 300 whisper weight at 88px is non-negotiable.
- Do not apply drop shadows or elevated cards; separation is achieved through hairline borders and tinted surface washes, not depth.
- Do not use a 0px or fully rounded button radius — the 2px micro-radius is a signature choice that keeps controls reading as editorial, not app-like.
- Do not use #ffffff pure white for any surface; the canvas must stay at #fefefc Parchment to preserve the warm paper feel.
- Do not stack more than one full-bleed photographic section on a single page; one cinematic moment per scroll is the rule.
- Do not use Playfair Display for anything other than a fallback — Rhymes Display is the primary display face and its 300 cut is what creates the signature voice.

## Surfaces

| Level | Name | Value | Purpose |
|-------|------|-------|---------|
| 0 | Parchment Canvas | `#fefefc` | Full-page background; the default wherever no container intervenes |
| 1 | Sage Highlight | `#ebf5ed` | Faint highlight wash for selected or active card states |
| 2 | Slate Mist Panel | `#bdd4f0` | Cool product-preview panel, hero card on lighter sections |

## Elevation

Legora has no shadow-based elevation. Depth is communicated exclusively through three mechanisms: (1) a dark cinematic photograph breaking the parchment plane, (2) full-bleed pastel washes that color a section without raising it, and (3) 1px hairline rules in #0a0a0a that separate rather than elevate. Any attempt to add a drop shadow will instantly push the design out of its editorial register and into generic SaaS territory.

## Imagery

Imagery is used as punctuation, not as illustration. The hero is one full-bleed dark cinematic still — a single frame of a person in a quiet interior, treated without gradient overlays or vignettes. Product surfaces elsewhere are not photographs but pastel-tinted UI mockups rendered in #bdd4f0 slate-blue and #ebf5ed sage blocks, with the actual application chrome (document lists, search overlays) sitting flat on top. No lifestyle photography, no stock imagery, no decorative illustration. Icons (visible in the nav and product UI) are thin-stroke line glyphs in #0a0a0a, roughly 1.5px stroke weight, monochrome.

## Layout

The page is a single centered column at max-width 1200px, but the hero breaks containment by going full-bleed edge-to-edge. The hero is a dark photographic background with a centered display headline in the lower third and a two-button stack beneath — this is the only asymmetric moment on the page. Below the hero the rhythm becomes strictly typographic: a partner logo bar (single row, no chrome), then a centered editorial intro paragraph set narrow (around 60% of the column width), then a three-column feature grid where each card is a tall pastel-tinted block with a product UI screenshot that bleeds to the card edge, followed by a wider two-column text+image section, and ending with a full-bleed closing statement at 88px serif. Vertical spacing is consistent at 80px between sections. Navigation is a fixed top bar that overlays the dark hero as black-on-white and transitions to white-on-black text on scroll. Density is compact but never cramped — the type does the heavy lifting and whitespace is generous between blocks.

## Agent Prompt Guide

**Quick Color Reference**
- text: #0a0a0a
- background: #fefefc (Parchment)
- border: #0a0a0a hairline
- muted text: #6b6b6b
- accent surface: #ebf5ed (Verdigris Wash)
- primary action: no distinct CTA color

**Example Component Prompts**
1. *Editorial hero*: Full-bleed dark photographic background. Centered display headline in Rhymes Display weight 300, 88px, #fefefc, letter-spacing -1.76px, line-height 0.95. Below the headline a subhead at 16px Suisse Int'l 450 in #fefefc, then a two-button stack: solid black button (#000000 fill, #fefefc text, 2px radius, 10/24 padding) and ghost outline button (1px #fefefc border, #fefefc text, 2px radius).
2. *Feature card grid*: Three columns, max-width 1200px, 24px gap. Each card is a full-bleed pastel wash (#ebf5ed, #bdd4f0, or #cbcbca) with no border, no shadow, and a product UI mockup bleeding to the card edges. Below each card, a 24px serif heading in #0a0a0a and 14px body in Smoke #6b6b6b.
3. *Two-column feature section*: Asymmetric 55/45 split, 64px gap. Image side: pastel-tinted product card (8px radius). Text side: 13px uppercase eyebrow in #6b6b6b, then 32px serif heading in #0a0a0a, then 16px body in #6b6b6b.
4. *Cookie consent card*: Fixed bottom-right, 8px radius, #fefefc fill, 1px #0a0a0a border, 16px internal padding. 13px body copy in #6b6b6b and a solid black 'Okay' button (#000000 fill, #fefefc text, 2px radius).
5. *Input field*: 1px #0a0a0a border, 8px radius, 12/14 padding, placeholder in #98a7aa Pewter Haze, value text in Suisse Int'l Medium 500 at 13px. Focus state swaps border to #ebf5ed.

## Editorial Voice

Every typographic choice reinforces the idea that this is a legal publication, not a software product. The 300-weight display serif at 88px with -1.76px tracking behaves like newspaper masthead type — the letters are pulled so close together that the word reads as a single gesture. The body set in Suisse Int'l 450 at 14-16px is closer to print column text than app UI. The 13px uppercase eyebrows in Smoke #6b6b6b mirror the kicker convention from editorial design. When a designer is tempted to 'modernize' the type — bumping the display to bold, opening up the tracking, switching to a neutral grotesk — they will inadvertently flatten the system into a generic B2B SaaS look. The restraint is the brand.

## Similar Brands

- **Linear** — Both use a near-monochrome canvas and let a single accent (Linear's purple, Legora's black) carry all primary action weight, with hairline borders and pastel-tinted feature panels
- **Harvey (legal AI)** — Same legal-tech context with editorial serif headlines and a restrained, magazine-like layout that signals premium expertise over product feature density
- **Notion** — Shared compact information density, monochrome neutrals, and the discipline of using 2px micro-radii on controls to keep the tone editorial rather than app-like
- **Stripe Press** — Same whisper-weight serif at large display sizes and a warm cream canvas with near-black ink — both treat their websites as editorial objects rather than product dashboards

## Quick Start

### CSS Custom Properties

```css
:root {
  /* Colors */
  --color-parchment: #fefefc;
  --color-ink: #000000;
  --color-graphite: #0a0a0a;
  --color-smoke: #6b6b6b;
  --color-iron: #444444;
  --color-verdigris-wash: #ebf5ed;
  --color-slate-mist: #bdd4f0;
  --color-pewter-haze: #98a7aa;

  /* Typography — Font Families */
  --font-sans-serif: 'sans-serif', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-rhymes-display: 'Rhymes Display', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-suisse-intl: 'Suisse Int'l', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-aktiv-grotesk-vf: 'Aktiv Grotesk VF', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-suisse-intl-book: 'Suisse Intl Book', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-playfair-display: 'Playfair Display', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-inter: 'Inter', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-suisse-intl-medium: 'Suisse Intl Medium', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;

  /* Typography — Scale */
  --text-caption: 11px;
  --leading-caption: 0.8;
  --tracking-caption: 0.1px;
  --text-heading-sm: 20px;
  --leading-heading-sm: 1.3;
  --tracking-heading-sm: 0px;
  --text-heading: 32px;
  --leading-heading: 1.1;
  --tracking-heading: -0.32px;
  --text-display: 88px;
  --leading-display: 0.95;
  --tracking-display: -1.76px;

  /* Typography — Weights */
  --font-weight-light: 300;
  --font-weight-regular: 400;
  --font-weight-w450: 450;
  --font-weight-medium: 500;

  /* Spacing */
  --spacing-4: 4px;
  --spacing-6: 6px;
  --spacing-8: 8px;
  --spacing-10: 10px;
  --spacing-12: 12px;
  --spacing-16: 16px;
  --spacing-20: 20px;
  --spacing-24: 24px;
  --spacing-32: 32px;
  --spacing-36: 36px;
  --spacing-40: 40px;
  --spacing-48: 48px;
  --spacing-56: 56px;
  --spacing-64: 64px;
  --spacing-80: 80px;
  --spacing-160: 160px;

  /* Layout */
  --page-max-width: 1200px;
  --section-gap: 80px;
  --card-padding: 24px;
  --element-gap: 10px;

  /* Border Radius */
  --radius-sm: 2px;
  --radius-lg: 8px;
  --radius-xl: 14px;
  --radius-3xl: 40px;

  /* Named Radii */
  --radius-tags: 2px;
  --radius-cards: 8px;
  --radius-inputs: 8px;
  --radius-buttons: 2px;

  /* Surfaces */
  --surface-parchment-canvas: #fefefc;
  --surface-sage-highlight: #ebf5ed;
  --surface-slate-mist-panel: #bdd4f0;
}
```

### Tailwind v4

```css
@theme {
  /* Colors */
  --color-parchment: #fefefc;
  --color-ink: #000000;
  --color-graphite: #0a0a0a;
  --color-smoke: #6b6b6b;
  --color-iron: #444444;
  --color-verdigris-wash: #ebf5ed;
  --color-slate-mist: #bdd4f0;
  --color-pewter-haze: #98a7aa;

  /* Typography */
  --font-sans-serif: 'sans-serif', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-rhymes-display: 'Rhymes Display', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-suisse-intl: 'Suisse Int'l', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-aktiv-grotesk-vf: 'Aktiv Grotesk VF', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-suisse-intl-book: 'Suisse Intl Book', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-playfair-display: 'Playfair Display', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-inter: 'Inter', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-suisse-intl-medium: 'Suisse Intl Medium', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;

  /* Typography — Scale */
  --text-caption: 11px;
  --leading-caption: 0.8;
  --tracking-caption: 0.1px;
  --text-heading-sm: 20px;
  --leading-heading-sm: 1.3;
  --tracking-heading-sm: 0px;
  --text-heading: 32px;
  --leading-heading: 1.1;
  --tracking-heading: -0.32px;
  --text-display: 88px;
  --leading-display: 0.95;
  --tracking-display: -1.76px;

  /* Spacing */
  --spacing-4: 4px;
  --spacing-6: 6px;
  --spacing-8: 8px;
  --spacing-10: 10px;
  --spacing-12: 12px;
  --spacing-16: 16px;
  --spacing-20: 20px;
  --spacing-24: 24px;
  --spacing-32: 32px;
  --spacing-36: 36px;
  --spacing-40: 40px;
  --spacing-48: 48px;
  --spacing-56: 56px;
  --spacing-64: 64px;
  --spacing-80: 80px;
  --spacing-160: 160px;

  /* Border Radius */
  --radius-sm: 2px;
  --radius-lg: 8px;
  --radius-xl: 14px;
  --radius-3xl: 40px;
}
```

---

## Extensão de 06/11/2026 — palco escuro, ouro e linguagem Apple Design

> Acrescentada a pedido do autor do projeto, que não gostou do visual só em creme e quis profundidade 3D e a linguagem da skill **Apple Design** (`.agents/skills/apple-design`). **Nada acima foi apagado.** Onde a extensão contradiz uma regra acima, a contradição está listada em "Regras originais que esta extensão substitui". Os tokens ficam em `static/css/tokens.css`.

### Superfícies alternadas

| Faixa | Fundo | Texto | Uso |
|---|---|---|---|
| Palco | `--obsidiana` `#0b0b0c` | `--luz` `#f5f5f7` | Hero, números, sócios, chamada final, rodapé, cabeçalho |
| Papel | `--parchment` `#fefefc` | `--tinta` `#1d1d1f` | Conteúdo de leitura (lista de áreas, história) |
| Marfim | `--marfim` `#f5f5f7` | `--tinta` | Faixa que destaca cartões brancos |

### Ouro do logotipo

Amostrado do arquivo oficial do logotipo: `--ouro-1` `#ac8c54`, `--ouro-2` `#c8a674`, `--ouro-3` `#e3c79d`. `--bronze` `#7d5f2a` é o ouro legível sobre fundo claro (cerca de 6:1). O dourado marca **a ação principal da tela**, os números, o foco e o monograma. Nunca vira cor de texto corrido.

### Componentes

| Componente | Regra |
|---|---|
| Botão | Pílula (`--raio-botao` 980px), 44px de altura mínima. Principal em `--ouro-2`; secundário em contorno. **Um principal por tela.** |
| Cartão claro | `--raio-cartao` 20px, fundo `#ffffff` sobre faixa marfim, `--sombra-cartao`. Inclina em 3D com o ponteiro. |
| Painel de vidro | `--raio-painel` 28px, `--sombra-vidro`. Só a foto da equipe na Home. |
| Link | "Saiba mais ›" em `--bronze`; sobre o palco, em `--ouro-2`. |
| Campo | Raio 12px, foco com halo dourado. |
| Cabeçalho | Escuro translúcido com `backdrop-filter`, fixo no topo. |

### Movimento 3D (CSS puro: `perspective` + `translateZ`)

O JavaScript só escreve variáveis CSS (`--rx`, `--ry`, `--p`, `--sy`, `--l`). Todo efeito é desligado por `prefers-reduced-motion` e em telas sem mouse preciso.

1. **Painel da Home:** nasce inclinado para trás e se endireita enquanto a página rola; o ponteiro inclina até 5° e 7°.
2. **Camadas de profundidade:** monograma dourado ao fundo, título em primeiro plano e 16 partículas em profundidades diferentes.
3. **Frase da história:** as palavras acendem uma a uma ao rolar.
4. **Cartões e fotos:** inclinação de até 10° com brilho dourado que segue o ponteiro.
5. **Números:** contam uma vez ao entrar na tela.

### Regras originais que esta extensão substitui

| Regra original | Nesta extensão |
|---|---|
| Sem sombras de elevação | Sombras suaves só em cartões claros e no painel de vidro |
| Botão de 2px de raio | Pílula |
| Sem cor cromática | Ouro do logotipo, só como destaque |
| Nunca `#ffffff` | Cartões do painel interno e dos canais de contato usam `#ffffff` sobre marfim, como no Apple Design |
| Apenas uma foto cinematográfica por página | Mantida: a Home tem a foto da equipe; as páginas internas usam o monograma, sem foto |
| Hero escuro com título na faixa inferior | Título no topo e foto abaixo, em painel de vidro |

Continuam valendo: serifa leve 300 nos títulos (Cormorant Garamond no lugar da Rhymes Display), Inter 450 no corpo, um único botão principal por tela, nenhum depoimento de cliente e nenhum degradê de fundo decorativo, exceto os dois brilhos radiais do palco e o ouro do logotipo.

---

## Extensão de 10/11/2026 — trilho cinematográfico e índice editorial

> Acrescentada no segundo ciclo de refinamento pedido pelo autor ("parecido com o reel, seguindo o que está nos arquivos"). Porta o padrão dos templates Framerate (hero fixo controlado pela rolagem, manchetes que trocam, medidor 00–100, abertura) para o stack do site (Flask + CSS + JS), **sem vídeo**: [conteudo.md](conteudo.md) decidiu não usar os vídeos do escritório, então o "filme" é a foto da equipe. **Nada acima foi apagado.** Os tokens novos estão em `static/css/tokens.css`.

### O momento 3D da Home passa a ser o trilho

| Peça | Regra |
|---|---|
| Trilho (`.trilho`) | Seção de 340svh no desktop e 280svh no celular (`--altura-trilho`, `--altura-trilho-movel`). O palco fica fixo (`position: sticky`, 100svh) enquanto a rolagem avança o filme. |
| Ato 1 (até 24% do trilho) | Título centrado à frente; a foto da equipe num painel de vidro (raio 28px, inclinado 12°) que se endireita, perde o raio e cresce até cobrir o palco. Os dois botões em pílula continuam aqui. |
| Ato 2 (o resto) | Sobre a foto em tela cheia, três manchetes trocam em partes iguais do progresso: rótulo em microtexto dourado, título em duas linhas curtas (Cormorant Garamond 300, até 128px, entrelinha 0,92), detalhe em Inter. As linhas entram por máscara (`translateY(112%)`, 780ms, `--ease-expo`); as anteriores saem por cima. |
| Véu (`.filme__veu`) | Degradê funcional, de baixo para cima, para o texto claro ler sobre a foto (`--veu-filme` = 0,38 de escurecimento mínimo em tela cheia), com uma faixa escura no topo sob o cabeçalho. Não é decoração. |
| Seta em círculo (`.seta-circulo`) | Rótulo em microtexto + disco de 56px com contorno dourado que inverte no hover. Ação única do ato 2 (WhatsApp). |
| Medidor (`.medidor`) | Linha vertical de 1px que enche em ouro + contador 00–100 no canto inferior direito. Decorativo (`aria-hidden`). |
| Abertura (`.abertura`) | Tela cheia com o logotipo dourado e uma linha que varre; some quando as fontes e a foto estão prontas (mínimo 0,9s, máximo 2,5s). Só na primeira página da aba (sessionStorage), nunca com movimento reduzido nem sem JavaScript. |
| Microtexto | 11px, peso 500, caixa-alta, tracking 0,12em (`--texto-micro`, `--tracking-micro`). Só no medidor, na abertura, nos rótulos das manchetes e na seta em círculo. |

### Índice de áreas (Home)

A grade de cartões brancos da Home saiu (era o ponto mais genérico do site, como a auditoria apontava). As oito áreas aparecem como índice editorial em duas colunas: nome em Cormorant Garamond 300 (28–40px), definição em Inter 14px, filetes de 1px, seta dourada e deslocamento de 12px no hover. Um botão de contorno fecha a seção. Cartões continuam só nas fotos (inclinação 3D), nos sócios e nos canais de contato.

### Acessibilidade e movimento

- Um único `h1` na Home (o nome do escritório); as manchetes são parágrafos.
- Só o ato visível recebe foco, cliques e leitor de tela: o script troca o atributo `inert` entre os atos.
- `prefers-reduced-motion` ou sem JavaScript: o trilho vira uma seção comum (título, foto e botões), sem abertura, sem medidor e sem manchetes. Telas com menos de 480px de altura (celular deitado) também recebem a versão parada.
- O JavaScript continua só escrevendo variáveis CSS (`--p`, `--a1`, `--escala`, `--dx`, `--dy`, `--veu` ...) e trocando classes; a profundidade segue em CSS puro.
- Cores: nenhum arquivo além de `tokens.css` escreve um valor de cor. As transparências usam os canais `rgba(var(--x-rgb), alfa)` declarados lá.

### Regras originais que esta extensão retoma ou mantém

| Regra | Nesta extensão |
|---|---|
| Título do hero na faixa inferior (design original) | Volta a valer no ato 2: as manchetes ficam no terço de baixo da foto |
| Uma foto cinematográfica por página | Mantida: a mesma foto faz o painel do ato 1 e a tela cheia do ato 2 |
| Sem degradê decorativo | Mantida: o véu é funcional (legibilidade) e os brilhos do fundo continuam os dois de 06/11 |
| Rótulos em caixa-alta só onde carregam informação | O microtexto fica limitado às quatro peças listadas acima |

## Extensão de 30/11/2026 — mídia gerada com IA: vídeo controlado pela rolagem e fotos nos topos

> Acrescentada no ciclo 8 do [auditoria.md](auditoria.md), a pedido do autor, para a aula de imagens e vídeo com IA. O "filme" da Home, que na extensão de 10/11 era a foto da equipe, passa a ser um vídeo controlado pela rolagem, como nas páginas de produto da Apple. **Nada acima foi apagado.** Não há token novo: as cores continuam em `static/css/tokens.css`.

### O filme da Home passa a ser vídeo

| Peça | Regra |
|---|---|
| Vídeo (`.filme__video`) | MP4 H.264 de cerca de 8 s, 24 quadros por segundo, sem som. 1280×720, com uma versão 720×1280 para tela em pé (`<source media="(orientation: portrait)">`). Um quadro-chave a cada 4 quadros, para a busca ser rápida nos dois sentidos. |
| Controle | O vídeo não toca sozinho. `static/js/site.js` leva o `currentTime` ao progresso do trilho e faz uma busca por vez: a próxima espera o evento `seeked`. |
| Enquadramento | `object-fit: cover`. O `object-position` vertical acompanha o progresso (`--p`) para o monograma terminar dentro do quadro. No celular o painel do ato 1 fica mais estreito e mais alto (até 340 px de largura e 48svh de altura). |
| Pôster | `static/img/hero-fachada-poster.webp` aparece enquanto o vídeo carrega. Sem JavaScript ou com movimento reduzido, o trilho vira uma seção comum com o pôster parado. |
| Foto da equipe | Sai do trilho e vai para um cartão abaixo da frase da história (`.afirmacao__foto`, até 1000 px), menor que o arquivo original. |

### Topo das páginas internas com foto

| Peça | Regra |
|---|---|
| Foto (`.palco--com-foto` com `.palco__foto`) | Uma foto 16:9 por página, em WebP de 1376 px (800 px em telas de até 880 px), atrás do palco. Quando há foto, o monograma de fundo do palco some. |
| Véu | Da esquerda para a direita, de 0,96 a 0,2 de obsidiana, e um degradê de baixo para cima. Ele é funcional: rótulo, título e texto ficam sobre a parte escura. |
| O que a foto pode mostrar | Só o que parte das fotos reais do escritório (fachada, monograma, sala de reuniões) ou uma natureza-morta sem texto legível. Sem pessoas geradas, mãos, balança, martelo ou estátua. |
| Acessibilidade e carga | A foto é decorativa: `alt=""` e `aria-hidden`. Leva `fetchpriority="high"` por ser a maior imagem do topo. |

### Regras originais que esta extensão retoma ou mantém

| Regra | Nesta extensão |
|---|---|
| Uma foto cinematográfica por página | Mantida: a Home tem o vídeo; Áreas, O escritório, Artigos e Contato têm uma foto cada no topo |
| Sem degradê decorativo | Mantida: os dois véus servem à leitura do texto sobre a imagem |

## Extensão de 30/11/2026 (ciclo 9) — regras de negócio aplicadas ao front

> Acrescentada no ciclo 9 do [auditoria.md](auditoria.md), a pedido do autor ("use minhas skills de front pra refinar o projeto, olhe as regras de negócios"). Nenhuma cor, fonte ou token novo: a mudança é de comportamento e de leitura, a partir do [briefing.md](briefing.md), do [conteudo.md](conteudo.md) e do Código de Ética e Disciplina da OAB. **Nada acima foi apagado.**

| Peça | Regra |
|---|---|
| Cabeçalho no celular | Até 880 px o botão **WhatsApp** fica fora do menu, ao lado do botão Menu, os dois com 44 px de altura. É a ação principal do site e quem chega pelo celular a tem a um toque em todas as páginas. O WhatsApp de dentro do menu some nessa faixa. Abaixo de 340 px os dois botões não cabem e o WhatsApp volta para o menu. A ordem do teclado segue a da tela: marca, WhatsApp, Menu. |
| Rodapé | Mostra os dois sócios com a inscrição na OAB/PB em todas as páginas, porque o art. 44 do Código de Ética e Disciplina da OAB pede o nome e o número de inscrição na publicidade do advogado. |
| Números da Home | Ficam no valor final, sem contagem. **Substitui** o item 5 do "Movimento 3D" de 06/11 ("Números: contam uma vez ao entrar na tela"): durante a contagem a página mostrava anos e áreas que o escritório nunca informou. |
| Texto sobre vídeo ou foto | O contraste é medido no pior ponto atrás de cada texto: o texto é escondido, o fundo é fotografado e conta o pixel no percentil 95 de luminância. O mínimo é 4,5:1 para texto comum e 3:1 para títulos, no computador, a 390 px e a 360 px. |
| Véu do trilho no celular | Até 880 px o véu escurece mais alto que no computador, porque as manchetes ocupam a metade de baixo da tela. O rótulo das manchetes passa a `--ouro-3`: em `--ouro-2`, sobre o monograma dourado do vídeo, caía a 2,9:1. |
| Topo das páginas internas no celular | Até 880 px a foto sai de trás do texto e vira uma faixa acima dele, inteira, com altura de `min(56vw, 360px)`. O texto fica no palco escuro. Atrás do texto, o título de Artigos caía a 2,5:1. No computador nada muda. |
| Medidor do trilho | A linha enche com `transform: scaleY(var(--p))`, a partir do `--p` que o `site.js` já escreve. O script não escreve mais altura a cada quadro. |
| Toque | No celular ou com ponteiro de toque, os links do rodapé, os dos canais de contato e "Ler/Abrir no site oficial" têm cerca de 40 px de área de toque. Antes tinham 17 a 20 px. |
| Prévia do link | Tags Open Graph em todas as páginas, com título, descrição e `static/img/compartilhar-mfv.jpg` (1200×630, recorte do pôster do vídeo), para o link compartilhado no WhatsApp mostrar a fachada. |

### Regras anteriores que esta extensão substitui ou mantém

| Regra | Nesta extensão |
|---|---|
| "Números: contam uma vez ao entrar na tela" (06/11) | Substituída: números parados no valor final |
| Foto do topo "atrás do palco" (30/11, ciclo 8) | Mantida no computador. No celular a foto fica acima do texto |
| Rótulo das manchetes em `--ouro-2` (10/11) | Passa a `--ouro-3`, o ouro claro do mesmo logotipo |
| Um botão principal por tela | Mantida: o WhatsApp do cabeçalho continua em contorno |

## Extensão de 01/12/2026 — Avaliação 2: referências usadas e chamada final com foto

> Acrescentada para a etapa 4 do guia da A2, que pede identificar os Design Systems usados. **Nada acima foi apagado.** Não há cor, fonte nem token novo.

### Referências usadas no projeto

| Referência | O que foi aproveitado |
|---|---|
| **Design System do professor** — **[preencher: quais dos arquivos `design_system1.html` a `design_system6.html`]** | **[preencher: elementos aproveitados]** |
| **Legora — Style Reference** (o texto original deste arquivo, entregue na A1) | Títulos em serifa leve com tracking negativo e corpo em sans humanista; muito espaço; uma foto cinematográfica por página; um botão sólido como única peça de alto contraste; linhas finas no lugar de sombra |
| **Linguagem Apple Design** (extensão de 06/11) | Palco escuro alternado com faixas claras; botão em pílula; vídeo controlado pela rolagem, como nas páginas de produto; profundidade 3D só com CSS |
| **Padrão Framerate** (extensão de 10/11) | Hero fixo durante a rolagem ("trilho"), manchetes que trocam com o progresso, medidor de 00 a 100 e tela de abertura |

### Como cada elemento aparece no site

| Elemento | No site |
|---|---|
| Tipografia | Cormorant Garamond 300 nos títulos (48 a 128 px) e Inter no corpo, servidas pelo próprio site (`static/fonts/`) |
| Cores | Palco obsidiana `#0b0b0c` com texto `#f5f5f7`; faixas papel e marfim; ouro do logotipo só na ação principal, nos números, no foco e no monograma. A mesma paleta está nos prompts de imagem e vídeo |
| Hierarquia | Um `h1` por página. Rótulo em caixa alta, título grande em serifa e subtítulo curto. Na Home, a hierarquia acompanha a rolagem: o nome do escritório, depois três manchetes |
| Espaçamentos | Escala `--espaco-*` de 4 a 160 px, com o intervalo fixo `--intervalo-secao` entre seções |
| Botões | Pílula com 44 px de altura mínima. Um principal por tela, em ouro; o secundário em contorno |
| Cards | Fotos em cartão com raio de 20 px (equipe, fachada, sócios), que inclinam até 10° com o ponteiro |
| Listas | Índice editorial de áreas, lista das oito áreas, canais de contato separados por fio e artigos com data |
| Animações e efeitos | Vídeo controlado pela rolagem (o parallax da etapa 5), painel que se endireita, palavras que acendem, partículas douradas e cabeçalho translúcido. Tudo desligado com `prefers-reduced-motion` |
| Tratamento de imagens | Uma imagem 16:9 por página, em WebP de 1376 e 800 px, com os objetos no terço direito, o lado esquerdo escuro e um véu medido para o texto |

### Chamada final da Home com foto (`.secao--com-foto`)

| Peça | Regra |
|---|---|
| Foto | A sala de reuniões pronta para a consulta (gerada com IA a partir da sala real), atrás de "Fale com a MFV.", em WebP de 1376 e 800 px, carregada só perto da tela (`loading="lazy"`). É decorativa (`alt=""`, `aria-hidden`) |
| Véu | Radial, mais escuro no centro, onde ficam o título e os botões, com fundo e topo em obsidiana para emendar com as seções vizinhas. Quando há foto, o monograma de fundo some |
| Contraste medido | Pior ponto atrás de cada texto: título de 12,8:1 a 13,7:1, texto de apoio de 8,6:1 a 9,4:1 e botão em contorno de 7,6:1 a 9,0:1, em 1440, 390 e 360 px |

### Regras anteriores que esta extensão mantém

| Regra | Nesta extensão |
|---|---|
| Uma foto cinematográfica por página (30/11) | Mantida. O topo de O escritório deixa de usar o quadro final do vídeo e ganha foto própria, o lustre da sala de reuniões |
| Texto sobre foto medido no pior ponto (30/11, ciclo 9) | Aplicada à chamada final |
