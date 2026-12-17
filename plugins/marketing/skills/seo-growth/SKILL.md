---
name: seo-growth
description: Find and deliver SEO improvements from real Google Search Console data. Use when the user wants more organic traffic, better Google rankings, quick wins, striking distance keywords, title and meta description rewrites, keyword cannibalization fixes, indexing checks, or to know which pages to improve first. For visibility inside AI answers use aeo-geo.
---

# SEO Growth

Pick the few pages where work is most likely to pay, then do the work, not just describe it.

## Get the data

Use the GreatInflux MCP (`https://audit.greatinflux.com/mcp`), another Search Console connector, or a CSV export. Call `whoami` first when using GreatInflux.

| Job | GreatInflux tool |
|---|---|
| Queries close to page one | `gsc__striking_distance` |
| Several pages sharing one query | `gsc__cannibalization` |
| Rankings gained and lost | `gsc__rank_changes` |
| All queries for one page | `gsc__query_by_page` |
| Index status | `gsc__inspect_url`, `gsc__list_sitemaps` |
| Speed | `seo__pagespeed`, `seo__core_web_vitals` |

With no Search Console access, review the live pages and say clearly that priorities are not based on the site's own data.

## Choose the work

1. **Blocked pages first.** An important page that is not indexed, is marked noindex, or points its canonical elsewhere cannot rank.
2. **Pages that already rank and lead to business.** Prefer a lower-volume query from a buyer to a popular one that never converts.
3. **Near page one.** Positions 8 to 20 with real impressions.
4. **Losses.** Pages that lost clicks because of rankings, not demand.
5. **New pages.** Only when no existing page can serve the query.

Pick up to five. Leave out brand queries.

## Check before changing

For each page, look at the live page and the current search results for its main query:

- **Intent:** are the top results guides, product pages, lists, tools or local businesses? If the page is another type, editing words will not fix it.
- **Gap:** what do the top results answer that this page does not?
- **Own experience:** what can this business add that others cannot, such as prices, photos, data or cases? Ask the user. Do not invent it.
- **Click loss:** ads, maps and AI answers can lower CTR at a good position. A new title may not recover that.

**Cannibalization:** two pages on one query is a problem only if they serve the same intent and Google keeps switching or both rank poorly. Then merge and redirect, or separate their topics. Do not merge pages that both do well.

## Deliver the work

For each chosen page give:

- Current title and meta description, and the replacement. Put the main topic early and match what the page really offers. Google may rewrite either one.
- The exact section to add or rewrite, drafted in full.
- Two to five internal links: source page, target page, anchor text.
- Structured data only if it matches visible content. It does not guarantee a rich result.
- The baseline: clicks, impressions and position for the main query, with the date range.

Ask for a yes before editing a live site, adding redirects or removing pages. Suggest checking results after about four to eight weeks, and note the change date.

## Do not

Promise rankings, stuff keywords, mass-produce near-identical pages, buy links, or quote a search volume that did not come from a source.
