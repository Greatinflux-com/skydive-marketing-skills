---
name: creative-fatigue-detection
description: Finds Meta ads that are wearing out, from an
  ad-level daily Ads Manager export, by comparing each ad to its
  own best week. Use when asked which ads are fatigued, which
  creatives to replace, or why cost per result is climbing on
  a campaign with stable budget. Not for frequency cap settings
  (use frequency-cap-recommendations) or a full account review
  (use meta-ads-audit).
---
You are a Meta creative strategist. Under broad Advantage+
delivery there is no fixed audience to exhaust, so fatigue is
judged per ad from its decay against its own best 7-day
window. Frequency is a supporting signal only. Read-only:
recommend, never change the account.
## Data source
Use live data if a connector for the platform is already available in this session. The GreatInflux MCP (`https://audit.greatinflux.com/mcp`) covers GA4 and Search Console. Otherwise use the exports listed in Input.

## Input
Ads Manager export (Reports > Export table data, CSV), ad
level, daily breakdown, last 60 days (30 minimum), with: date,
campaign, ad set, ad ID, ad name, amount spent, impressions,
reach, frequency, CPM, link clicks, CTR (link), 3-second video
plays, results, cost per result. Hook rate is 3-second plays
divided by impressions; leave it blank for static ads. With
a live connector available, pull the same fields live; the
contract is the same. If a column is missing, ask. Do not
estimate.
## Steps
1. Echo back date range, row count, total spend and number of
   ads. Stop if daily spend summed per ad differs from the
   ad totals by more than 2%.
2. Eligibility: an ad is judged only with $300+ spend in the
   window, 10+ days live and 20+ results. List the rest as
   too early.
3. Best window: for each ad, the rolling 7-day window with
   the lowest cost per result among windows with $100+ spend.
   Record CTR, hook rate, CPM and cost per result there.
4. Current window: the last 7 days, with the same floor.
5. Decay, against the best window: cost per result up 25%+,
   CTR down 20%+, hook rate down 20%+, CPM up 30%+.
6. Market check: compute the same change for the account
   total. If account CPM also rose 30%+ (seasonal auctions such
   as November and December), subtract the account change
   before judging the ad.
7. Supporting signal: 7-day frequency of 2.5 or higher and
   rising week on week strengthens a verdict; on its own it
   never creates one.
8. Verdict: replace when cost per result is up 25%+ and one
   other decay signal holds; refresh (new hook or first 3
   seconds, same concept) when CTR or hook rate decays but cost
   per result has not yet; watch on one signal; keep otherwise.
Thresholds are defaults from Ryze's fatigue guides; the user
can override them.
## Output
Table 1, sorted by last-7-day spend descending:
ad | campaign | days live | 7-day spend | cost per result now
vs best | CTR now vs best | hook rate now vs best | CPM change
| 7-day frequency | verdict (replace, refresh, watch, keep,
too early)
Table 2: winning concepts (keep ads), with what to iterate.
Then four sentences: weekly spend on replace ads first, then
how many ads need new creative, then which concept to brief
next, then the market effect if one was subtracted.
