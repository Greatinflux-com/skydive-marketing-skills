# Plays

Contents: 1 Competitor ads · 2 Search and AI visibility · 3 Landing page walkthrough · 4 Search Console quick wins · 5 Ad account waste review · 6 Business Profile audit · 7 Social drafts · 8 Weekly report

Screens change. If a button named here is missing, look for the closest match and report the difference instead of guessing.

## 1. Competitor ads

**Inputs:** 2 to 5 competitor names or domains, country.

**Screen work**
1. Open the Meta Ad Library (`facebook.com/ads/library`). Set the country and choose all ads.
2. Search each competitor. Confirm it is the right page by its name, logo and website.
3. Record up to 10 active ads each: start date, format, first line, offer, call to action, landing page.
4. Open the Google Ads Transparency Center (`adstransparency.google.com`) and repeat by domain.

**Report columns:** competitor, platform, start date, format, hook, offer, CTA, landing page, ad URL.

**Analysis:** group ads by hook and offer. An ad that has run for a long time is a hint that it works, not proof. These libraries do not show conversions, and usually not spend. Find the angle nobody uses and the buyer question nobody answers.

**Deliver:** a pattern table, then three original ad concepts for the user. Never copy a competitor's wording or images.

## 2. Search and AI visibility

**Inputs:** 5 to 10 questions or keywords buyers use, brand name, domain, location.

**Screen work**
1. Use a private window, so past searches have less effect. Location still matters, so note it.
2. Google each query. Record ads, AI answer, map results, and the first five normal results.
3. Ask the same question in the AI assistants the user cares about, in a new chat each time. Do not mention the brand in the question.
4. Record which brands are named and which sources are linked.

**Report columns:** query, engine, date, location, brand present (yes or no), position or order, competitors named, sources cited.

**Analysis:** look for pages and third-party sites that are cited again and again. Those are the places to improve or earn a mention. AI answers vary between runs, so repeat important questions and report the count, such as "named in 2 of 3 runs".

**Deliver:** a gap table, and an outline for the one page most worth creating or improving.

## 3. Landing page walkthrough

**Inputs:** page URL, who lands there and from where, the one action wanted.

**Screen work**
1. Open the page at desktop width, then at phone width (about 390 px).
2. Without scrolling, write down what is offered, for whom, and what to do next.
3. Scroll slowly. Note each section, claim, proof, and every call to action.
4. Click the main call to action and look at the form or checkout. **Do not submit it.** Count required fields.
5. Note anything slow, broken, covered by a popup, or hard to tap.

**Report:** answers to step 2, ordered section list, proof seen, required fields, problems with a screenshot or location.

**Analysis:** check in this order, because a later fix cannot rescue an earlier failure:
1. Match: does the page repeat the promise of the ad or search?
2. Clarity: is the offer clear without scrolling?
3. Belief: is each big claim backed by proof close to it?
4. Friction: what can be removed between wanting and doing?
5. Mobile: does all of this hold on a phone?

**Deliver:** rewritten headline, subheading and button text, plus the top fixes. Call them hypotheses unless there is test data.

## 4. Search Console quick wins

**Inputs:** verified property, brand terms to leave out.

**Screen work**
1. Open Search Console and confirm the property name.
2. Performance > Search results. Set the last 3 months and the main country if there is one.
3. Turn on clicks, impressions, CTR and position.
4. Export > Download CSV. Unzip it and find `Queries.csv`.

**Analysis:** run the script (Python 3.8+, no packages, works offline):

```bash
python scripts/gsc_quick_wins.py Queries.csv --brand "acme,acme co"
```

It lists two groups:
- **Near page one:** average position 8 to 20 with real impressions. Improve the page that ranks.
- **Low CTR for this site:** position 1 to 7, with CTR well under this site's own median at similar positions. Read the results page before rewriting the title, because ads, maps or an AI answer may be taking the clicks.

`Queries.csv` does not say which page ranks. Click the query in Search Console and open the Pages tab before recommending a change.

**Deliver:** for the top three queries, the ranking page, the search intent, a new title and meta description, and the section to add.

## 5. Ad account waste review

**Inputs:** platform, account name, what counts as a conversion, target cost per conversion.

**Screen work**
1. Confirm the account name. Set the last 30 days, and leave out recent days if conversions arrive late.
2. Check conversion tracking first: which actions are counted, and whether they recorded recently.
3. Campaigns: record spend, clicks, conversions, cost per conversion and budget status.
4. Google Ads: open the search terms report, sort by cost, record the top 50. Meta Ads: record spend, frequency and results by ad.

**Report columns:** item, campaign, spend, clicks, conversions, cost per conversion, status.

**Analysis:** if tracking is broken, stop there. Fixing it is the only recommendation. Otherwise sort items into: clearly irrelevant, relevant but too expensive, and too little data. Zero conversions is weak evidence until spend is well past the target cost per conversion.

**Deliver:** a negative keyword list with match types, ads to review, and the spend each covers. Say "spend without a recorded conversion", not "money saved". Change nothing without a yes for each change.

## 6. Business Profile audit

**Inputs:** business name, city, main service, 3 local competitors (or find them).

**Screen work**
1. Search the main service plus city in Google Maps. Note the location used and the first results.
2. Open the user's profile and each competitor's.
3. Record main category, rating, review count, newest review date, owner replies, photos, hours, services, website link.
4. Compare name, address and phone with the website's contact page.

**Report columns:** field, user's business, competitor 1, competitor 2, competitor 3.

**Analysis:** put wrong facts first (hours, phone, category), then missing details, then reviews and photos. Map results change by street, so one search is not a ranking report.

**Deliver:** a corrected profile text, a services list, and a polite review request to send to every customer. Do not offer rewards for reviews or ask only happy customers.

## 7. Social drafts

**Inputs:** platform, audience, goal, one real source: a story, result, article or product.

**Prepare first:** write the posts in chat and get them approved before opening the scheduler. Each post needs one idea, a specific first line, a fact the user can prove, and one next step.

**Screen work**
1. Open the scheduling tool and confirm the account or page name.
2. Paste each approved post exactly. Add the approved image and alt text.
3. Click **Save draft**. If only Publish or Schedule exists, stop and ask.

**Change `DO NOT` to:** publish, schedule, reply, message, follow or delete. Saving a draft is allowed.

**Report columns:** post, account, saved as draft (yes or no), draft URL.

## 8. Weekly report

**Inputs:** analytics, search and ads accounts available, the goal, who will read it.

**Screen work**
1. Use the last full week and the week before, with the same days. Use the same range in every tool.
2. Analytics: sessions, key events, and revenue if tracked, by channel.
3. Search Console: clicks, impressions, top pages gained and lost. The newest days can be incomplete.
4. Ads: spend, conversions, cost per conversion.

**Report columns:** metric, this week, previous week, source, date range.

**Analysis:** work out each change yourself from the two numbers. Do not add conversions from different platforms together, because each can claim the same sale. State a cause only if something on screen supports it.

**Deliver:** one page. Result against the goal, what changed, why (seen or inferred), what to do next week, and what needs a decision.
