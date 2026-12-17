# Marketing Skills and AI Marketing Agents

**106 marketing skills and 2 marketing agents for Claude Code, Codex, Cursor and ChatGPT Skydive.** They cover SEO, AEO, GEO, GA4, Google Search Console (GSC), Google Ads, Meta Ads, copywriting and growth. Free and open source, by [GreatInflux](https://greatinflux.com).

[Install](#install) · [Pick a skill](#pick-a-skill) · [Use your GA4 and GSC data](#use-your-ga4-and-gsc-data) · [Skydive](#use-it-with-chatgpt-skydive) · [FAQ](#faq)

## Install

In Claude Code:

```
/plugin marketplace add Greatinflux-com/skydive-marketing-skills
/plugin install marketing@greatinflux
```

That installs the GreatInflux skills, agents and data connection. Add the other two sets only if you need them, because every installed skill takes some of your assistant's attention:

```
/plugin install growth-skills@greatinflux
/plugin install ads-analytics-skills@greatinflux
```

For Codex, Cursor and other tools that read `SKILL.md` files, copy the skill folders you want from `plugins/<name>/skills/` into your tool's skills folder.

## Pick a skill

| You want to | Ask | Skill |
|---|---|---|
| Know why traffic changed | "Why did our organic traffic drop last month?" | [ga4-gsc-insights](plugins/marketing/skills/ga4-gsc-insights/SKILL.md) |
| Rank higher on Google | "Find our SEO quick wins and write the new titles" | [seo-growth](plugins/marketing/skills/seo-growth/SKILL.md) |
| Appear in ChatGPT, Gemini and AI Overviews | "Why does ChatGPT recommend our competitors?" | [aeo-geo](plugins/marketing/skills/aeo-geo/SKILL.md) |
| Let an agent do marketing work on screen | "Write a Skydive task to check competitors' ads" | [skydive-marketing](plugins/marketing/skills/skydive-marketing/SKILL.md) |
| Get help choosing what to do | "Use the marketing agent to get us more leads" | [marketing-agent](plugins/marketing/agents/marketing-agent.md) |
| Run a full search review | "Use the SEO agent on our site" | [seo-agent](plugins/marketing/agents/seo-agent.md) |

| Plugin | Skills | Covers | Author |
|---|---|---|---|
| [marketing](plugins/marketing) | 4, plus 2 agents | SEO, AEO, GEO, GA4, GSC, screen agents | GreatInflux |
| [growth-skills](plugins/growth-skills/skills) | 53 | Copywriting, CRO, email, launch, pricing, social, referrals | [Corey Haines](https://github.com/coreyhaines31/marketingskills) |
| [ads-analytics-skills](plugins/ads-analytics-skills/skills) | 49 | Google, Meta, LinkedIn, TikTok, Microsoft and Reddit Ads, attribution, reporting | [Ryze AI](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills), adapted |

## Use your GA4 and GSC data

The `marketing` plugin includes the GreatInflux MCP server, which gives your assistant read-only access to your own Google Analytics 4 and Search Console data.

1. Sign in at [audit.greatinflux.com](https://audit.greatinflux.com) and connect GA4 and Search Console.
2. In Claude Code, run `/mcp`, choose `greatinflux` and sign in.
3. Ask: *"Which keywords are we ranking 8 to 20 for, and what should change on those pages?"*

In other MCP clients, add `https://audit.greatinflux.com/mcp` as a connector. You do not need it: the skills also work with CSV exports and other connectors.

## Use it with ChatGPT Skydive

Skydive is OpenAI's screen agent in the ChatGPT app for Mac. Skills do not install into it. Instead, `skydive-marketing` writes a clear task that you paste into Skydive, then analyses the report it brings back. You can also copy a play from the [eight marketing plays](plugins/marketing/skills/skydive-marketing/references/plays.md).

## Safety

GreatInflux skills are read-only by default and tell the agent to get your yes before it publishes, sends, spends or changes anything. That is an instruction, not a lock, so watch what your agent does.

## FAQ

**What are marketing skills?** Folders of instructions that teach an AI assistant to do a marketing job in a set way. The assistant loads one when your request matches it.

**What is the difference between SEO, AEO and GEO?** SEO helps pages rank in search. Answer engine optimization (AEO) makes a page easy to use as a direct answer. Generative engine optimization (GEO) helps AI systems find and mention a brand.

**Is it free?** Yes. The skills are MIT licensed. Your AI assistant may have its own costs.

## More marketing skills worth knowing

Not included here, but useful: [claude-seo](https://github.com/AgriciDaniel/claude-seo), [claude-blog](https://github.com/AgriciDaniel/claude-blog), [aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills), [ai-marketing-skills](https://github.com/ericosiu/ai-marketing-skills), [notfair-plugin](https://github.com/nowork-studio/notfair-plugin), [mcp-gsc](https://github.com/AminForou/mcp-gsc), and Ryze AI's [separate platform skills](https://github.com/Ryze-AI-Adgent).

## Contributing

Open an issue with the job you want a skill for, or a pull request. Run `python -m unittest discover tests` first. Fixes to the two third-party plugins belong in their original repositories.

## License and credits

GreatInflux work is [MIT](LICENSE). Third-party plugins keep their authors' MIT licences and list our changes in their READMEs. GreatInflux is not affiliated with or endorsed by OpenAI, Anthropic, Google, Corey Haines or Ryze AI. Skydive and ChatGPT are products of OpenAI.
