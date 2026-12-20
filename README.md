# MemeCMO.ai — Site

Multi-language landing page for MemeCMO.ai, a Generative Engine Optimization (GEO) consultancy.

- **Live**: https://memecmo.ai
- **Hosting**: Vercel (static)
- **Languages**: English (default), 中文, Tiếng Việt, Filipino, ภาษาไทย, Bahasa Melayu

## Architecture

This is a static site built from a single template + 6 translation JSON files. No frontend framework, no build step on Vercel — everything is generated locally and committed.

```
memecmo-site/
├── _src/
│   ├── template.html        ← single source of truth for HTML/CSS/JS
│   ├── i18n/
│   │   ├── en.json          ← English (default, master)
│   │   ├── zh.json          ← 中文
│   │   ├── vi.json          ← Tiếng Việt
│   │   ├── fil.json         ← Filipino
│   │   ├── th.json          ← ภาษาไทย
│   │   └── ms.json          ← Bahasa Melayu
│   ├── build.js             ← generator (vanilla Node, no deps)
│   └── make_og.py           ← regenerate og.png (Python + PIL)
│
├── index.html               ← built EN page (default, root)
├── zh/index.html            ← built per-locale pages
├── vi/index.html
├── fil/index.html
├── th/index.html
├── ms/index.html
│
├── llms.txt                 ← LLM-readable site summary (AEO)
├── robots.txt               ← allow major AI crawlers
├── sitemap.xml              ← auto-generated, with hreflang per URL
├── og.png                   ← 1200×630 social card
├── favicon.svg
└── vercel.json              ← redirects, headers
```

## Editing content

1. Edit the relevant `_src/i18n/<lang>.json`. Keys mirror across languages.
2. Run `node _src/build.js` from the repo root.
3. The 6 `index.html` files and `sitemap.xml` are regenerated.
4. `git add -A && git commit -m "..." && git push` — Vercel auto-deploys.

To regenerate `og.png`: `python3 _src/make_og.py` (requires Pillow: `pip install Pillow`).

## SEO / AEO included

- **Per-page**: localized `<title>`, `description`, `keywords`, canonical URL, Open Graph, Twitter Card.
- **hreflang**: full mesh between all 6 locales + `x-default` → English.
- **JSON-LD**: 5 schema blocks per page — `Organization`, `WebSite`, `WebPage`, `Service`, `FAQPage`.
- **llms.txt**: machine-readable site summary specifically for AI assistants (the meta-eat-its-own-dogfood part — we run a GEO firm).
- **robots.txt**: explicitly allows GPTBot, ChatGPT-User, OAI-SearchBot, PerplexityBot, Google-Extended, ClaudeBot, anthropic-ai, Applebot-Extended, Bytespider, CCBot, MistralAI-User, etc.
- **sitemap.xml**: every URL declares its hreflang siblings.
- **HSTS / X-Frame-Options / Referrer-Policy / Permissions-Policy**: set in `vercel.json`.

## Navigation

One definition for every page: `_src/nav.json` (labels in the eight site languages, where each item
goes). `build.js`, `build-about.js` and the Python builders (through `_src/sitenav.py`) read it; no page
keeps a nav of its own, and the hand-kept `compare/index.html` is patched by `build_articles.py`.

The items, in the order of a visitor's questions: **Product** (what is it) · **Pricing** (what does it
cost) · **MCP** (how does it plug into my AI and my systems) · **Articles** (what do you know) ·
**About** (who are you). **API** is defined in `nav.json` but not shown yet: it joins after MCP, and the
footer, once the app has an API page in its six languages (add `"api"` to `items`). Home sections
(methods, platform, promises, markets, contact) are read by scrolling and are not nav items. Guide,
Demo, Compare, the US site, Contact, Privacy, Terms and llms.txt are in the footer; the US site is also
the last entry of the language menu.

Rule for changes: six items at most; a seventh goes in only when one comes out. Panels (Product /
Developers / Resources / Company) are for a site with more than about twenty destinations; this one has
fourteen.

## Articles column

The nav's **Articles** link opens `/articles/` (and `/<locale>/articles/` in every site language), an index of
articles that are published from time to time. Build it, then the rest, in this order:

```
python3 _src/build_articles.py     # article pages, the 8 index pages, _src/articles/registry.json
node _src/build.js                 # home pages + sitemap (reads the registry)
node _src/build-about.js
python3 _src/build_geo_vietnam.py
python3 _src/build_media_partner_vi.py
```

An article is a copy file in `_src/articles/` (one block per language) plus its data in `_src/articles/data/`;
numbers are filled from the data, never typed into the copy. To add one, follow `sea_ai_sources_2026_11.py`
and add it to `entries()` in `_src/build_articles.py`. An index shows each article in the locale's language
when that version exists, else the nearest (zh-hant → zh, then English).

## Deployment

Vercel deploys automatically on `main` push. No build command, no install command — the repo is the deployment.

DNS:
- `memecmo.ai` (apex) → A `216.198.79.1` (Vercel)
- `www.memecmo.ai` → CNAME `cname.vercel-dns.com.`
- www domain redirects to apex (308 Permanent), configured both in Vercel Domains and as a fallback in `vercel.json`.

## Adding a new language

1. Copy `_src/i18n/en.json` to `_src/i18n/<code>.json` and translate.
2. Add the locale code to the `LOCALES` array in `_src/build.js`.
3. Run `node _src/build.js`. A new `<code>/index.html` appears.
4. Commit + push.

## Contact

liujunshuo1987@gmail.com
