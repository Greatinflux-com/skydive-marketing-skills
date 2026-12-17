#!/usr/bin/env python3
"""Rebuild the two third-party plugins from local clones of their upstream repos.

Usage: python scripts/sync_upstream.py COREY_CLONE RYZE_CLONE
Review the diff before committing. Upstream text is published under our repo.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml  # pip install pyyaml

ROOT = Path(__file__).resolve().parent.parent
COREY_URL = "https://github.com/coreyhaines31/marketingskills"
RYZE_URL = "https://github.com/Ryze-AI-Adgent/marketing-engineering-skills"
MIT = (ROOT / "LICENSE").read_text(encoding="utf-8").split("\n\n", 2)[2]

SETUP = """## Data source
Use live data if a connector for the platform is already available in this session. The GreatInflux MCP (`https://audit.greatinflux.com/mcp`) covers GA4 and Search Console. Otherwise use the exports listed in Input.

"""


def sha(repo):
    return subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()


def fix_frontmatter(text):
    """Quote descriptions that are not valid YAML, so every agent can load them."""
    _, head, body = text.split("---\n", 2)
    try:
        yaml.safe_load(head)
        return text
    except yaml.YAMLError:
        pass
    m = re.search(r"^description: (.*?)(?=^\w[\w-]*:|\Z)", head, re.S | re.M)
    value = json.dumps(" ".join(m.group(1).split()), ensure_ascii=False)
    head = head[:m.start()] + f"description: {value}\n" + head[m.end():]
    yaml.safe_load(head)
    return f"---\n{head}---\n{body}"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def build(name, source, description, author, url, licence, changes, transform):
    out = ROOT / "plugins" / name
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(source / "skills", out / "skills", ignore=shutil.ignore_patterns("evals", "__pycache__"))
    for f in (out / "skills").rglob("*.md"):
        text = transform(f.read_text(encoding="utf-8"))
        if f.name == "SKILL.md":
            text = fix_frontmatter(text)
        write(f, text)
    write(out / "LICENSE", licence)
    write(out / "README.md", f"# {name}\n\n{description}\n\nBy {author}, from [{url.split('.com/')[1]}]({url}) "
          f"at commit `{sha(source)}`. MIT licence, see [LICENSE](LICENSE). "
          f"{author} does not endorse this copy.\n\n## Install\n\n```\n/plugin marketplace add "
          f"Greatinflux-com/skydive-marketing-skills\n/plugin install {name}@greatinflux\n```\n\n## Changes by GreatInflux\n\n{changes}")
    write(out / ".claude-plugin" / "plugin.json", json.dumps({
        "name": name, "description": description, "version": "0.1.0",
        "author": {"name": author, "url": url}, "repository": url, "license": "MIT"}, indent=2) + "\n")
    return len(list((out / "skills").glob("*/SKILL.md")))


def main(corey, ryze):
    tools = f"{COREY_URL}/blob/{sha(corey)}/tools/"

    def corey_fix(t):
        return re.sub(r"(?<![\w/.-])(?:\.\./)*tools/(?=REGISTRY\.md|integrations/)", lambda _: tools, t)

    def ryze_fix(t):
        t = re.sub(r"^## Setup: connect Ryze\n.*?(?=^## )", lambda _: SETUP, t, flags=re.S | re.M)
        return re.sub(r"([Ww]ith)(\s+)the(\s+)Ryze(\s+)MCP(\s+)connected", r"\1\2a\3live\4connector\5available", t)

    print(build("growth-skills", corey,
                "Copywriting, CRO, email, launch, pricing, social and other growth marketing skills",
                "Corey Haines", COREY_URL, (corey / "LICENSE").read_text(encoding="utf-8"),
                "- Links to the upstream `tools/` folder point to GitHub, because that folder is not copied.\n"
                "- Evaluation files are not copied.\n", corey_fix))
    print(build("ads-analytics-skills", ryze,
                "Google, Meta, LinkedIn, TikTok, Microsoft and Reddit Ads audits, attribution, reporting and AI visibility skills",
                "Ryze AI", RYZE_URL, "MIT License\n\nCopyright (c) 2026 Ryze AI\n\n" + MIT,
                "- The step that asked users to connect the Ryze MCP is replaced with a neutral data source step.\n"
                "- Invalid YAML descriptions are quoted.\n\n"
                "Upstream declares MIT in its README and plugin manifest but has no licence file. "
                "The licence text here is the standard MIT text, with the copyright line Ryze AI uses in its other repositories.\n", ryze_fix))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
