#!/usr/bin/env python3
"""Render assets/stats.svg: an htop-style card from live GitHub data: summary meters, a 30-day
activity strip, and a process list where each of my public (non-fork) repos is a "process".

Run by .github/workflows/stats.yml every day. Needs GITHUB_TOKEN in the environment.
Standard library only.
"""
import datetime as dt
import html
import json
import os
import sys
import urllib.request

USER = os.environ.get("GH_USER", "Vishwa173")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "stats.svg")

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100, orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        databaseId
        stargazerCount
        pushedAt
        primaryLanguage { name color }
        languages { totalSize }
        defaultBranchRef { target { ... on Commit { history { totalCount } } } }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

FONT = 'ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, Consolas, "Liberation Mono", monospace'


def fetch():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats-card"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        sys.exit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]


def streaks(days):
    """Current and longest daily streaks. A quiet today doesn't break the current streak."""
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        longest = max(longest, run)
    current = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"]:
            current += 1
        elif i == 0:
            continue
        else:
            break
    return current, longest


SHORT = {"JavaScript": "js", "TypeScript": "ts", "Python": "python", "Go": "go", "Java": "java",
         "HTML": "html", "CSS": "css", "Shell": "shell", "C++": "c++", "Rust": "rust"}


def ago(iso, now):
    """Compact age like htop's TIME column: 3h, 4d, 2mo, 1y."""
    t = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    s = (now - t).total_seconds()
    for unit, size in (("y", 31536000), ("mo", 2592000), ("d", 86400), ("h", 3600), ("m", 60)):
        if s >= size:
            return f"{int(s // size)}{unit}"
    return "now"


def size(n):
    """Bytes as htop prints memory: 812B, 17.6K, 1.2M."""
    for unit, k in (("M", 1 << 20), ("K", 1 << 10)):
        if n >= k:
            return f"{n / k:.1f}{unit}"
    return f"{n}B"


def code_bytes(repo):
    return (repo.get("languages") or {}).get("totalSize", 0)


def commits(repo):
    ref = repo.get("defaultBranchRef") or {}
    return ((ref.get("target") or {}).get("history") or {}).get("totalCount", 0)


def esc(s):
    return html.escape(str(s), quote=True)


def render(u):
    cc = u["contributionsCollection"]
    days = sorted((d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]),
                  key=lambda d: d["date"])
    cur, best = streaks(days)
    last30 = days[-30:]
    # The profile repo itself (named after the user) is not a project, so leave it out.
    repos = [r for r in u["repositories"]["nodes"] if r["name"].lower() != USER.lower()]
    stars = sum(r["stargazerCount"] for r in repos)

    nowdt = dt.datetime.now(dt.timezone.utc)
    now = nowdt.strftime("%Y-%m-%d %H:%M UTC")
    procs = repos[:7]
    total_commits = sum(commits(r) for r in repos)
    running = sum(1 for r in repos if (nowdt - dt.datetime.fromisoformat(r["pushedAt"].replace("Z", "+00:00"))).days < 7)

    W, H = 860, 330
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Live GitHub stats for {esc(USER)}, htop style">']
    o.append(f"""<style>
  text {{ font-family: {FONT}; font-size: 13px; fill: #c9d1d9; }}
  .cy {{ fill: #56d4dd; }} .gr {{ fill: #3FB950; }} .am {{ fill: #F5A524; }} .dm {{ fill: #6e7681; }} .wh {{ fill: #e6edf3; font-weight: 700; }}
  .grow {{ transform-box: fill-box; transform-origin: left; animation: grow 1.1s cubic-bezier(.2,.7,.3,1) both; }}
  @keyframes grow {{ from {{ transform: scaleX(0); }} }}
  .up {{ transform-box: fill-box; transform-origin: bottom; animation: up .8s ease-out both; }}
  @keyframes up {{ from {{ transform: scaleY(0); }} }}
  .blink {{ animation: blink 1.2s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: .25; }} }}
</style>""")
    o.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="#0d1117" stroke="#30363d"/>')

    # --- top left: htop summary lines -----------------------------------------
    x0, rx = 24, 470
    o.append(f'<text x="{x0}" y="30" class="am" style="font-weight:700">github <tspan class="dm" style="font-weight:400">· live</tspan></text>')
    o.append(f'<circle cx="{x0+116}" cy="26" r="4" fill="#3FB950" class="blink"/>')
    lines = [
        ("Tasks", f'<tspan class="wh">{len(repos)}</tspan> repos, <tspan class="gr">{running}</tspan> running, <tspan class="am">{stars}★</tspan>'),
        ("Mem", f'<tspan class="wh">{size(sum(code_bytes(r) for r in repos))}</tspan> of code across <tspan class="wh">{total_commits}</tspan> commits'),
        ("Load", f'<tspan class="wh">{cc["contributionCalendar"]["totalContributions"]}</tspan> contributions in the last year'),
        ("Uptime", f'<tspan class="wh">{cur}d</tspan> streak, <tspan class="wh">{best}d</tspan> best'),
    ]
    for i, (k, v) in enumerate(lines):
        o.append(f'<text x="{x0}" y="{54 + i * 20}"><tspan class="cy">{esc(k)}:</tspan> {v}</text>')

    # --- top right: 30-day activity -------------------------------------------
    o.append(f'<text x="{rx}" y="30" class="am" style="font-weight:700">activity <tspan class="dm" style="font-weight:400">· last 30 days</tspan></text>')
    peak = max((d["contributionCount"] for d in last30), default=0) or 1
    base, maxh, aw = 112, 64, W - 24 - rx
    step = aw / max(len(last30), 1)
    for i, d in enumerate(last30):
        c = d["contributionCount"]
        h = max(maxh * c / peak, 2)
        fill = "#3FB950" if c else "#21262d"
        o.append(f'<rect class="up" style="animation-delay:{0.3+i*0.02:.2f}s" x="{rx+i*step:.1f}" y="{base-h:.1f}" width="{step-2:.1f}" height="{h:.1f}" rx="1" fill="{fill}"><title>{d["date"]}: {c}</title></rect>')

    # --- process list: one row per repo ---------------------------------------
    cols = [("PID", 24, "end", 64), ("USER", 80, "start", 0), ("S", 158, "start", 0), ("LANG", 184, "start", 0),
            ("RES", 330, "end", 0), ("STARS", 390, "end", 0), ("PUSHED", 470, "end", 0), ("COMMAND", 500, "start", 0)]
    hy = 146
    o.append(f'<rect x="12" y="{hy-14}" width="{W-24}" height="19" fill="#3FB950"/>')
    for name, x, anchor, ax_ in cols:
        xx = ax_ or x
        o.append(f'<text x="{xx}" y="{hy}" text-anchor="{anchor}" style="fill:#0d1117;font-weight:700">{name}</text>')
    for i, r in enumerate(procs):
        y = hy + 22 + i * 20
        state = "R" if (nowdt - dt.datetime.fromisoformat(r["pushedAt"].replace("Z", "+00:00"))).days < 7 else "S"
        lang = r["primaryLanguage"] or {"name": "-", "color": "#8b949e"}
        sel = i == 0
        if sel:
            o.append(f'<rect x="12" y="{y-14}" width="{W-24}" height="19" fill="#1f6f78"/>')
        base_cls = 'style="fill:#e6edf3"' if sel else ''
        o.append(f'<text x="64" y="{y}" text-anchor="end" {base_cls}>{(r["databaseId"] or 0) % 100000}</text>')
        o.append(f'<text x="80" y="{y}" {base_cls}>vishwa</text>')
        o.append(f'<text x="158" y="{y}" class="{"gr" if state == "R" else "dm"}" style="font-weight:700">{state}</text>')
        o.append(f'<circle cx="188" cy="{y-4}" r="4" fill="{esc(lang["color"] or "#8b949e")}"/>')
        o.append(f'<text x="198" y="{y}" {base_cls}>{esc(SHORT.get(lang["name"], lang["name"][:6].lower()))}</text>')
        o.append(f'<text x="330" y="{y}" text-anchor="end" class="wh">{size(code_bytes(r))}</text>')
        o.append(f'<text x="390" y="{y}" text-anchor="end" class="am">{r["stargazerCount"]}</text>')
        o.append(f'<text x="470" y="{y}" text-anchor="end" {base_cls}>{ago(r["pushedAt"], nowdt)}</text>')
        o.append(f'<text x="500" y="{y}" class="{"wh" if sel else "cy"}">./{esc(r["name"].lower())}</text>')

    # --- htop function-key bar ------------------------------------------------
    keys = [("F1", "Help"), ("F2", "Setup"), ("F3", "Search"), ("F5", "Tree"), ("F10", "Quit")]
    kx, ky = x0, 314
    for k, label in keys:
        o.append(f'<text x="{kx}" y="{ky}" class="wh">{k}</text>')
        kx += len(k) * 8 + 2
        o.append(f'<rect x="{kx}" y="{ky-12}" width="{len(label)*8+8}" height="16" fill="#1f6f78"/>')
        o.append(f'<text x="{kx+4}" y="{ky}" style="fill:#0d1117;font-weight:700">{label}</text>')
        kx += len(label) * 8 + 18
    o.append(f'<text x="{W-24}" y="{ky}" text-anchor="end" class="dm">synced {now}</text>')

    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    svg = render(fetch())
    with open(OUT, "w") as f:
        f.write(svg + "\n")
    print(f"wrote {os.path.normpath(OUT)}")
