---
name: aeo-geo
description: Improve how a brand appears in AI answers such as ChatGPT, Google AI Overviews, Gemini, Claude and Perplexity. Use for answer engine optimization (AEO), generative engine optimization (GEO), AI search visibility, getting cited or recommended by AI, AI referral traffic, or making a page easier to quote. For normal Google rankings use seo-growth.
---

# AEO and GEO

**AEO** makes a page the clear answer to a question. **GEO** makes a brand one that AI systems find, trust and mention. Both rest on normal SEO: a page that cannot be crawled or found is rarely cited.

## 1. Measure first

1. Write 10 to 20 questions a real buyer would ask, without the brand name. Mix "best X for Y", "X vs Y", "how much does X cost" and "how do I fix Z". Take wording from Search Console queries, sales calls and reviews.
2. Ask each question in a new chat in each assistant that matters, three times. Answers change between runs.
3. Record: engine, date, country, brand named (yes or no), competitors named, sources linked, anything wrong about the brand.
4. Report counts, such as "named in 4 of 30 runs". Do not turn a small sample into a score.

If you cannot run these assistants yourself, use the `skydive-marketing` skill to write a screen task for it. Never present your own opinion as what another assistant answered.

## 2. Check access

- `robots.txt` and any firewall: search crawlers and training crawlers are often separate. Check each company's current documentation before advising a block, because blocking a search crawler can remove the site from its answers.
- Main content is in the HTML, not only added by scripts.
- The page is indexed and can show a snippet (`gsc__inspect_url` in the GreatInflux MCP).

`llms.txt` is optional. Do not sell it as a ranking factor.

## 3. Improve the page

Take the page that should be the source for a question it is missing:

1. Put the question in a heading, as buyers ask it.
2. Answer it directly in the first one to three sentences, so it makes sense when quoted alone.
3. Support it with something specific: a number with its source and date, a worked example, a comparison table, or a real case.
4. Name things in full. "GreatInflux ONE Dashboard" is clearer to quote than "our platform".
5. Show who wrote it, why they know, and when it was last checked.
6. Say who the product is not for. Honest limits make comparisons useful.

Write the new section in full. Ask for missing facts instead of inventing them.

## 4. Improve the evidence elsewhere

List the sources cited most in step 1. For each, choose one honest route: correct a wrong listing, pitch useful data to the author, join a relevant directory, or answer in a community with the affiliation stated. No fake reviews, hidden promotion or paid mentions presented as independent.

Keep the name, description, prices and contact details the same on the website and main profiles.

## 5. Track

- Repeat the same questions each month with the same settings.
- AI referrals in GA4: use `ga4__run_report` with dimension `sessionSource` and metrics `sessions` and `keyEvents`, then look for sources such as `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `claude.ai` and `copilot.microsoft.com`. Many AI visits arrive without a source, so this is a minimum.
- Google AI Overviews visits usually appear as normal Google organic traffic.

## Output

A table of question, engine, times named out of runs, competitors and cited sources. Then the one page to fix first with the finished text, up to three off-site actions, and what is unknown. No one can guarantee a citation.
