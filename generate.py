import hashlib
import html
import io
import json
import math
import os
import re
import textwrap
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from PIL import Image

USERNAME = "devilofrdx12"
DISPLAY_NAME = "HARI KARTHICK"
FALLBACK_BIO = "Building full-stack AI systems, embedded hardware & interactive 3D web experiences."
FALLBACK_LOCATION = "Coimbatore, India"
ROLE_LABEL = "Full-Stack & AI developer"
WEBSITE_URL = "https://github.com/devilofrdx12"
OUT_DIR = Path("assets")
EXCLUDED_REPOS = {USERNAME.lower(), "skills-introduction-to-git"}

STACK_ITEMS = [
    ("TypeScript", "#3178C6", "TS"),
    ("Python", "#3776AB", "Py"),
    ("Java", "#F89820", "Jv"),
    ("C++", "#00599C", "C+"),
    ("React", "#61DAFB", "Re"),
    ("Next.js", "#F2ECEC", "Nx"),
    ("Node.js", "#5FA04E", "JS"),
    ("Tailwind", "#38BDF8", "TW"),
    ("Three.js", "#F2ECEC", "3D"),
    ("SQLite", "#44A8E0", "DB"),
    ("CUDA", "#76B900", "CU"),
    ("MATLAB", "#E16737", "ML"),
    ("Git", "#F05032", "Gt"),
    ("Vercel", "#F2ECEC", "▲"),
]

BG = "#0B0505"
BORDER = "#221212"
TILE_BG = "#160A0A"
TILE_BORDER = "#271313"
TEXT = "#F2ECEC"
MUTED = "#9A8E8E"
RED = "#FF2A2A"
CORAL = "#FF6B6B"
FONT_STACK = "'JetBrains Mono', 'Fira Code', 'SFMono-Regular', Consolas, monospace"

AVATAR_PALETTE = [
    "#140404",
    "#2E0606",
    "#540808",
    "#850B0B",
    "#B81212",
    "#E61E1E",
    "#FF4242",
    "#FF7878",
]

HEATMAP_PALETTE = ["#180A0A", "#570A0A", "#9E1111", "#E61E1E", "#FF6B6B"]
WAFFLE_PALETTE = ["#EB1E1E", "#EAE2E2", "#F2796B", "#8F1111", "#5E4646"]

FONT_5X7 = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10111", "10001", "10001", "01110"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10011", "10101", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["01110", "10000", "11110", "10001", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
}


def esc(text):
    return html.escape(str(text or ""), quote=True)


def fmt_num(n):
    if n >= 10000:
        return f"{n / 1000:.1f}k"
    return f"{n:,}"


def short_hash(seed):
    return hashlib.sha1(f"{USERNAME}:{seed}".encode()).hexdigest()[:7]


def http_json(url, data=None, headers=None):
    req_headers = {"User-Agent": "RedSquares-Generator"}
    if headers:
        req_headers.update(headers)
    payload = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=payload, headers=req_headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


def fetch_github_data():
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        query = """
        query($login: String!) {
          user(login: $login) {
            name
            bio
            location
            avatarUrl
            createdAt
            websiteUrl
            contributionsCollection {
              totalCommitContributions
              totalPullRequestContributions
              totalIssueContributions
              restrictedContributionsCount
              contributionCalendar {
                totalContributions
                weeks {
                  contributionDays {
                    contributionCount
                    date
                  }
                }
              }
            }
            pinnedItems(first: 6, types: REPOSITORY) {
              nodes {
                ... on Repository {
                  name
                  description
                  url
                  stargazerCount
                  primaryLanguage { name }
                  repositoryTopics(first: 3) {
                    nodes { topic { name } }
                  }
                }
              }
            }
            repositories(first: 100, ownerAffiliations: OWNER, isFork: false, orderBy: {field: STARGAZERS, direction: DESC}) {
              totalCount
              nodes {
                name
                description
                url
                stargazerCount
                primaryLanguage { name }
                repositoryTopics(first: 3) {
                  nodes { topic { name } }
                }
                languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
                  edges {
                    size
                    node { name }
                  }
                }
              }
            }
          }
        }
        """
        res = http_json(
            "https://api.github.com/graphql",
            data={"query": query, "variables": {"login": USERNAME}},
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        u = res["data"]["user"]
        cc = u["contributionsCollection"]
        cal = cc["contributionCalendar"]
        repos_all = u["repositories"]["nodes"]
        pinned = [r for r in u["pinnedItems"]["nodes"] if r]
        featured = list(pinned) if pinned else [r for r in repos_all if r["name"].lower() not in EXCLUDED_REPOS][:4]
        lang_bytes = {}
        total_stars = 0
        for r in repos_all:
            total_stars += r["stargazerCount"]
            for edge in r["languages"]["edges"]:
                lname = edge["node"]["name"]
                lang_bytes[lname] = lang_bytes.get(lname, 0) + edge["size"]
        return {
            "name": u["name"] or DISPLAY_NAME,
            "bio": u["bio"] or FALLBACK_BIO,
            "location": u["location"] or FALLBACK_LOCATION,
            "avatar_url": u["avatarUrl"],
            "created_year": u["createdAt"][:4],
            "website": u["websiteUrl"] or WEBSITE_URL,
            "total_contributions": cal["totalContributions"],
            "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
            "prs": cc["totalPullRequestContributions"],
            "issues": cc["totalIssueContributions"],
            "stars": total_stars,
            "repos_count": u["repositories"]["totalCount"],
            "weeks": cal["weeks"],
            "languages": lang_bytes,
            "featured": [
                {
                    "name": r["name"],
                    "description": r["description"] or "Public repository on GitHub.",
                    "url": r["url"],
                    "stars": r["stargazerCount"],
                    "language": (r["primaryLanguage"] or {}).get("name") or "Code",
                    "topics": [t["topic"]["name"] for t in r["repositoryTopics"]["nodes"]],
                }
                for r in featured[:6]
            ],
        }

    user = http_json(f"https://api.github.com/users/{USERNAME}")
    repos = http_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated")
    own_repos = [r for r in repos if not r.get("fork")]
    own_repos.sort(key=lambda r: (r.get("stargazers_count", 0), r.get("pushed_at", "")), reverse=True)
    lang_counts = {}
    for r in own_repos:
        if r.get("language"):
            lang_counts[r["language"]] = lang_counts.get(r["language"], 0) + max(1, r.get("size", 1))
    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=364)
    start -= timedelta(days=(start.weekday() + 1) % 7)
    weeks = []
    cur = start
    while cur <= today:
        days = []
        for _ in range(7):
            if cur <= today:
                days.append({"date": cur.isoformat(), "contributionCount": 0})
            cur += timedelta(days=1)
        weeks.append({"contributionDays": days})
    return {
        "name": user.get("name") or DISPLAY_NAME,
        "bio": user.get("bio") or FALLBACK_BIO,
        "location": user.get("location") or FALLBACK_LOCATION,
        "avatar_url": user.get("avatar_url") or f"https://github.com/{USERNAME}.png",
        "created_year": (user.get("created_at") or "2024")[:4],
        "website": user.get("blog") or WEBSITE_URL,
        "total_contributions": 0,
        "commits": 0,
        "prs": 0,
        "issues": 0,
        "stars": sum(r.get("stargazers_count", 0) for r in own_repos),
        "repos_count": user.get("public_repos", len(own_repos)),
        "weeks": weeks,
        "languages": lang_counts or {"TypeScript": 45, "Python": 25, "Java": 15, "C++": 10, "CSS": 5},
        "featured": [
            {
                "name": r["name"],
                "description": r.get("description") or "Public repository on GitHub.",
                "url": r["html_url"],
                "stars": r.get("stargazers_count", 0),
                "language": r.get("language") or "Code",
                "topics": (r.get("topics") or [])[:3],
            }
            for r in [x for x in own_repos if x["name"].lower() not in EXCLUDED_REPOS][:4]
        ],
    }


def compute_streaks(weeks):
    days = [d for w in weeks for d in w["contributionDays"]]
    best_len = 0
    best_dates = []
    cur_dates = []
    for d in days:
        if d["contributionCount"] > 0:
            cur_dates.append(d["date"])
            if len(cur_dates) >= best_len:
                best_len = len(cur_dates)
                best_dates = list(cur_dates)
        else:
            cur_dates = []
    cur_streak = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        cur_streak += 1
        idx -= 1
    best_range = ""
    best_month = datetime.now(timezone.utc).strftime("%b %Y")
    if best_dates:
        s_dt = datetime.fromisoformat(best_dates[0])
        e_dt = datetime.fromisoformat(best_dates[-1])
        best_range = f"{s_dt.strftime('%b %d')} - {e_dt.strftime('%b %d')}"
        best_month = e_dt.strftime("%b %Y")
    return cur_streak, best_len, best_range, best_month, set(best_dates)


def apportion_100(lang_dict):
    items = sorted(lang_dict.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total = sum(v for _, v in items)
    if total <= 0:
        return [("TypeScript", 100)]
    raw = [(k, (v / total) * 100.0) for k, v in items]
    floored = [(k, int(math.floor(p))) for k, p in raw]
    rem = 100 - sum(p for _, p in floored)
    order = sorted(range(len(raw)), key=lambda i: raw[i][1] - floored[i][1], reverse=True)
    for i in order[:rem]:
        k, p = floored[i]
        floored[i] = (k, p + 1)
    return [(k, p) for k, p in floored if p > 0]


def svg_shell(width, height, body, extra_css="", rx=16):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none">'
        f"<style>"
        f"text{{font-family:{FONT_STACK};}}"
        f"@keyframes fadeIn{{from{{opacity:0}}to{{opacity:1}}}}"
        f".fade{{animation:fadeIn .6s ease both;}}"
        f"{extra_css}"
        f"</style>"
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{rx}" fill="{BG}" stroke="{BORDER}"/>'
        f"{body}"
        f"</svg>"
    )


def build_hero(data):
    req = urllib.request.Request(data["avatar_url"], headers={"User-Agent": "RedSquares-Generator"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        img = Image.open(io.BytesIO(resp.read())).convert("L")
    grid = 38
    img = img.resize((grid, grid), Image.Resampling.LANCZOS)
    pixels = list(img.get_flattened_data() if hasattr(img, "get_flattened_data") else img.getdata())
    sorted_px = sorted(pixels)
    p_low = sorted_px[int(len(sorted_px) * 0.05)]
    p_high = max(p_low + 1, sorted_px[int(len(sorted_px) * 0.96)])
    rects = []
    sq, gap = 5.0, 1.2
    x0, y0 = 24.0, 22.0
    for r in range(grid):
        for c in range(grid):
            val = pixels[r * grid + c]
            norm = max(0.0, min(1.0, (val - p_low) / (p_high - p_low)))
            idx = int(norm * (len(AVATAR_PALETTE) - 1))
            color = AVATAR_PALETTE[idx]
            x = x0 + c * (sq + gap)
            y = y0 + r * (sq + gap)
            rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{sq}" height="{sq}" rx="1.2" fill="{color}"/>')

    words = DISPLAY_NAME.upper().split()
    longest_cols = max(len(w) for w in words) * 6 - 1
    step = min(8.6, 490.0 / max(1, longest_cols))
    box = step * 0.82
    tx0, ty0 = 308.0, 34.0
    line_h = 7 * step + 10
    for li, word in enumerate(words):
        for ci, ch in enumerate(word):
            glyph = FONT_5X7.get(ch, FONT_5X7[" "])
            for row_i, row in enumerate(glyph):
                for col_i, bit in enumerate(row):
                    if bit == "1":
                        col_global = ci * 6 + col_i
                        lx = tx0 + col_global * step
                        ly = ty0 + li * line_h + row_i * step
                        seed = (col_global * 37 + row_i * 17 + li * 53) % 11
                        # Assign ~18% of text pixels random independent blinking even during calm hold
                        pick = (col_global * 29 + row_i * 41 + li * 71) % 17
                        if pick == 0:
                            cls = "ht hb1"
                            delay = ((col_global * 13 + row_i * 7) % 19) * 0.17
                        elif pick == 5:
                            cls = "ht hb2"
                            delay = ((col_global * 19 + row_i * 11) % 23) * 0.15
                        elif pick == 11:
                            cls = "ht hb3"
                            delay = ((col_global * 11 + row_i * 23) % 17) * 0.21
                        else:
                            cls = "ht"
                            delay = col_global * 0.032 + seed * 0.025
                        rects.append(
                            f'<rect class="{cls}" style="animation-delay:{delay:.3f}s" '
                            f'x="{lx:.1f}" y="{ly:.1f}" width="{box:.1f}" height="{box:.1f}" rx="1.6" fill="#E81919"/>'
                        )

    # Portrait pixels turn cleanly OFF and ON in place (opacity only, no scale/transform)
    # Grouped into 24 scattered pixel buckets for crisp 120fps GPU compositing & compact SVG size
    portrait_rects = rects[: grid * grid]
    name_rects = rects[grid * grid :]
    buckets = [[] for _ in range(24)]
    for idx, rect_svg in enumerate(portrait_rects):
        r, c = divmod(idx, grid)
        b = (c * 7 + r * 13 + (r * c) * 3) % len(buckets)
        buckets[b].append(rect_svg)
    portrait_groups = [
        f'<g class="px" style="animation-delay:{b * 0.045:.3f}s">{"".join(items)}</g>'
        for b, items in enumerate(buckets)
    ]

    hero_css = (
        "@keyframes pxToggle{0%,56%,100%{opacity:1}60%{opacity:0}66%{opacity:1}69%{opacity:0}76%{opacity:1}}"
        ".px{animation:pxToggle 11s steps(1,end) infinite;will-change:opacity;}"
        "@keyframes hSnap{0%,56%,100%{opacity:1}61%{opacity:0}67%{opacity:1}71%{opacity:0}79%{opacity:1}}"
        ".ht{animation:hSnap 11s steps(1,end) infinite;will-change:opacity;}"
        "@keyframes hBlinkA{0%,18%,24%,62%,68%,100%{opacity:1}20%{opacity:0}64%{opacity:.15}}"
        ".hb1{animation:hBlinkA 3.7s steps(1,end) infinite;will-change:opacity;}"
        "@keyframes hBlinkB{0%,31%,36%,79%,85%,100%{opacity:1}33%{opacity:.1}82%{opacity:0}}"
        ".hb2{animation:hBlinkB 4.9s steps(1,end) infinite;will-change:opacity;}"
        "@keyframes hBlinkC{0%,44%,52%,90%,96%,100%{opacity:1;transform:scale(1) translateZ(0)}47%{opacity:0;transform:scale(1.18) translateZ(0)}93%{opacity:.2;transform:scale(0.85) translateZ(0)}}"
        ".hb3{transform-box:fill-box;transform-origin:center;animation:hBlinkC 6.1s steps(1,end) infinite;will-change:transform,opacity;}"
        "@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}"
        ".dot{animation:blink 1.6s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
    )

    bio_lines = textwrap.wrap(data["bio"], width=44)[:2]
    bio_y = ty0 + len(words) * line_h + 22
    bio_svg = []
    for i, line in enumerate(bio_lines):
        bio_svg.append(
            f'<text x="{tx0}" y="{bio_y + i * 24:.1f}" fill="{TEXT}" font-size="16" font-weight="700">{esc(line)}</text>'
        )
    loc_y = bio_y + len(bio_lines) * 24 + 14
    loc_svg = (
        f'<rect class="dot" x="{tx0}" y="{loc_y - 10:.1f}" width="10" height="10" rx="2.2" fill="{RED}"/>'
        f'<text x="{tx0 + 18}" y="{loc_y:.1f}" fill="{MUTED}" font-size="13.5">{esc(data["location"])}</text>'
    )
    return svg_shell(840, 280, "".join(portrait_groups) + "".join(name_rects) + "".join(bio_svg) + loc_svg, extra_css=hero_css)


def build_about(data, longest, best_month):
    year = datetime.now(timezone.utc).year
    rows = []
    for idx, r in enumerate(data["featured"][:3]):
        name = r["name"]
        desc = r["description"] if r["description"] != "Public repository on GitHub." else ""
        msg = f"{name}: {desc}" if desc else name
        if len(msg) > 46:
            msg = msg[:43].rstrip() + "..."
        if idx == 0:
            rows.append((short_hash(f"head-{name}"), "(HEAD → main) ", f"working on {msg}", "recent"))
        else:
            rows.append((short_hash(f"work-{name}"), "", f"worked on {msg}", "recent"))
    rows.extend([
        (short_hash(f"contrib-{data['total_contributions']}"), "", f"made {data['total_contributions']:,} contributions in the last year", str(year)),
        (short_hash(f"streak-{longest}"), "", f"kept a {longest} {'day' if longest == 1 else 'days'} streak going", best_month),
        (short_hash("init"), "", f"init: {ROLE_LABEL}, {data['location']}", f"since {data['created_year']}"),
    ])
    y_start = 82
    row_step = 34
    y_end = y_start + (len(rows) - 1) * row_step
    card_h = y_end + 32
    parts = [
        f'<rect class="dot" x="30" y="28" width="10" height="10" rx="2.5" fill="{RED}"/>',
        f'<text x="50" y="39" fill="{TEXT}" font-size="18" font-weight="700">about</text>',
        f'<text x="122" y="39" fill="{MUTED}" font-size="14">git log --graph</text>',
        f'<line class="rail" x1="40.5" y1="{y_start}" x2="40.5" y2="{y_end}" stroke="{RED}" stroke-opacity="0.85" stroke-width="2.2"/>',
    ]
    about_css = (
        "@keyframes railDraw{0%,62%,100%{transform:scaleY(1) translateZ(0);opacity:1}70%{transform:scaleY(0) translateZ(0);opacity:0}88%{transform:scaleY(1) translateZ(0);opacity:1}}"
        ".rail{transform-box:fill-box;transform-origin:center top;animation:railDraw 11s cubic-bezier(.4,0,.2,1) infinite;will-change:transform,opacity;}"
        "@keyframes rowDraw{0%,60%,100%{opacity:1}69%{opacity:0}76%{opacity:1}}"
        ".row{animation:rowDraw 11s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
        "@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}"
        ".dot{animation:blink 1.6s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
    )
    for i, (h, prefix, msg, dt) in enumerate(rows):
        y = y_start + i * row_step
        delay = f"{i * 0.28:.2f}s"
        if i == 0:
            node = f'<rect x="34" y="{y - 11}" width="13" height="13" rx="3" fill="{BG}" stroke="{RED}" stroke-width="2.2"/>'
        else:
            node = f'<rect x="34" y="{y - 11}" width="13" height="13" rx="3" fill="{RED}"/>'
        if prefix:
            text_el = (
                f'<text x="136" y="{y}" font-size="14" font-weight="700">'
                f'<tspan fill="{CORAL}">{esc(prefix)}</tspan>'
                f'<tspan fill="{TEXT}">{esc(msg)}</tspan>'
                f"</text>"
            )
        else:
            text_el = f'<text x="136" y="{y}" fill="{TEXT}" font-size="14" font-weight="700">{esc(msg)}</text>'
        parts.append(
            f'<g class="row" style="animation-delay:{delay}">'
            f"{node}"
            f'<text x="68" y="{y}" fill="{MUTED}" font-size="13.5">{esc(h)}</text>'
            f"{text_el}"
            f'<text x="808" y="{y}" fill="{MUTED}" font-size="13" text-anchor="end">{esc(dt)}</text>'
            f"</g>"
        )
    return svg_shell(840, card_h, "".join(parts), extra_css=about_css)


def build_stack():
    parts = [
        f'<rect class="dot" x="30" y="24" width="10" height="10" rx="2.5" fill="{RED}"/>',
        f'<text x="50" y="35" fill="{TEXT}" font-size="18" font-weight="700">stack</text>',
        f'<text x="118" y="35" fill="{MUTED}" font-size="14">ls ~/stack | wc -l  {len(STACK_ITEMS[:14])}</text>',
    ]
    cols = 7
    tile_w, tile_h, gap = 104, 92, 10
    start_x = (840 - (cols * tile_w + (cols - 1) * gap)) / 2
    start_y = 54
    stack_css = (
        "@keyframes flipWave{0%,60%,100%{transform:scaleX(1) translateZ(0);opacity:1}69%{transform:scaleX(0.04) translateZ(0);opacity:.2}78%{transform:scaleX(1) translateZ(0);opacity:1}}"
        ".tile{transform-box:fill-box;transform-origin:center;animation:flipWave 11s cubic-bezier(.4,0,.2,1) infinite;will-change:transform,opacity;}"
        "@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}"
        ".dot{animation:blink 1.6s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
    )
    for idx, (label, accent, glyph) in enumerate(STACK_ITEMS[:14]):
        r, c = divmod(idx, cols)
        x = start_x + c * (tile_w + gap)
        y = start_y + r * (tile_h + gap)
        cx = x + tile_w / 2
        s_delay = f"{idx * 0.14:.2f}s"
        parts.append(
            f'<g class="tile" style="animation-delay:{s_delay}">'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{tile_w}" height="{tile_h}" rx="12" fill="{TILE_BG}"/>'
            f'<rect x="{cx - 19:.1f}" y="{y + 15:.1f}" width="38" height="38" rx="9" fill="{accent}"/>'
            f'<text x="{cx:.1f}" y="{y + 40:.1f}" fill="#0B0505" font-size="16" font-weight="900" text-anchor="middle">{esc(glyph)}</text>'
            f'<text x="{cx:.1f}" y="{y + 74:.1f}" fill="{TEXT}" font-size="12.5" font-weight="700" text-anchor="middle">{esc(label)}</text>'
            f"</g>"
        )
    return svg_shell(840, 274, "".join(parts), extra_css=stack_css)


def build_stats(data):
    parts = [
        f'<rect x="30" y="28" width="11" height="11" rx="2.5" fill="{RED}"/>',
        f'<text x="50" y="39" fill="{TEXT}" font-size="18" font-weight="700">stats</text>',
        f'<text x="116" y="39" fill="{MUTED}" font-size="14">log scale</text>',
        f'<rect x="518" y="28" width="11" height="11" rx="2.5" fill="{RED}"/>',
        f'<text x="538" y="39" fill="{TEXT}" font-size="18" font-weight="700">languages</text>',
    ]
    metrics = [
        ("commits", data["commits"]),
        ("PRs", data["prs"]),
        ("issues", data["issues"]),
        ("stars", data["stars"]),
        ("repos", data["repos_count"]),
    ]
    stats_css = (
        "@keyframes colFade{0%,60%,100%{opacity:1;transform:translate3d(0,0,0)}69%{opacity:0;transform:translate3d(0,6px,0)}78%{opacity:1;transform:translate3d(0,0,0)}}"
        ".col{animation:colFade 11s cubic-bezier(.4,0,.2,1) infinite;will-change:transform,opacity;}"
        "@keyframes capPulse{0%,100%{opacity:1}50%{opacity:.55}}"
        ".cap{animation:capPulse 2.0s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
        "@keyframes wfSweep{0%,60%,100%{opacity:1;transform:scale(1) translateZ(0)}69%{opacity:0;transform:scale(0.3) translateZ(0)}78%{opacity:1;transform:scale(1) translateZ(0)}}"
        ".wf{transform-box:fill-box;transform-origin:center;animation:wfSweep 11s cubic-bezier(.4,0,.2,1) infinite;will-change:transform,opacity;}"
    )
    base_y = 212
    bar_w, brick_h, brick_gap = 60, 8.5, 2.0
    for i, (label, val) in enumerate(metrics):
        cx = 58 + i * 92
        x = cx - bar_w / 2
        bricks = 1 if val <= 0 else max(1, min(11, round(math.log10(val + 1) * 2.4)))
        col_parts = []
        for b in range(bricks):
            by = base_y - (b + 1) * (brick_h + brick_gap)
            if b == bricks - 1:
                color = CORAL
                cls = f' class="cap" style="animation-delay:{i * 0.25:.2f}s"'
            else:
                ratio = b / max(1, bricks - 1)
                r_ch = int(148 + ratio * 92)
                color = f"#{r_ch:02x}1111"
                cls = ""
            col_parts.append(f'<rect{cls} x="{x:.1f}" y="{by:.1f}" width="{bar_w}" height="{brick_h}" rx="2" fill="{color}"/>')
        top_y = base_y - bricks * (brick_h + brick_gap) - 10
        col_parts.append(f'<text x="{cx}" y="{top_y:.1f}" fill="{TEXT}" font-size="17" font-weight="800" text-anchor="middle">{esc(fmt_num(val))}</text>')
        col_parts.append(f'<text x="{cx}" y="234" fill="{MUTED}" font-size="13" text-anchor="middle">{esc(label)}</text>')
        parts.append(f'<g class="col" style="animation-delay:{i * 0.26:.2f}s">{"".join(col_parts)}</g>')

    langs = apportion_100(data["languages"])
    cells = []
    for idx, (_, pct) in enumerate(langs):
        cells.extend([WAFFLE_PALETTE[idx % len(WAFFLE_PALETTE)]] * pct)
    cells = (cells + [WAFFLE_PALETTE[-1]] * 100)[:100]
    wx0, wy0, wsq, wgap = 518.0, 62.0, 13.5, 2.4
    for i, color in enumerate(cells):
        r, c = divmod(i, 10)
        parts.append(
            f'<rect class="wf" style="animation-delay:{r * 0.14 + c * 0.04:.2f}s" '
            f'x="{wx0 + c * (wsq + wgap):.1f}" y="{wy0 + r * (wsq + wgap):.1f}" '
            f'width="{wsq}" height="{wsq}" rx="2.5" fill="{color}"/>'
        )
    for idx, (lname, pct) in enumerate(langs):
        ly = 76 + idx * 27
        color = WAFFLE_PALETTE[idx % len(WAFFLE_PALETTE)]
        parts.append(f'<rect x="694" y="{ly - 10}" width="11" height="11" rx="2.5" fill="{color}"/>')
        parts.append(f'<text x="712" y="{ly}" fill="{TEXT}" font-size="13" font-weight="700">{esc(lname[:11])}</text>')
        parts.append(f'<text x="816" y="{ly}" fill="{MUTED}" font-size="12.5" text-anchor="end">{pct}%</text>')

    return svg_shell(840, 260, "".join(parts), extra_css=stats_css)


def build_streak(data, cur_streak, longest, best_range, best_dates):
    weeks = data["weeks"][-53:]
    all_counts = [d["contributionCount"] for w in weeks for d in w["contributionDays"]]
    max_c = max(all_counts) if all_counts else 0
    parts = [
        f'<rect x="30" y="28" width="11" height="11" rx="2.5" fill="{RED}"/>',
        f'<text x="50" y="39" fill="{TEXT}" font-size="18" font-weight="700">streak</text>',
    ]
    gx0, gy0, sq, gap = 62.0, 94.0, 9.5, 2.0
    step = sq + gap
    for row_idx, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        parts.append(f'<text x="54" y="{gy0 + row_idx * step + 8:.1f}" fill="{MUTED}" font-size="11" text-anchor="end">{label}</text>')

    last_month = None
    last_label_x = -50.0
    total_days = sum(len(w["contributionDays"]) for w in weeks)
    seen = 0
    for wi, w in enumerate(weeks):
        wx = gx0 + wi * step
        if w["contributionDays"]:
            dt = datetime.fromisoformat(w["contributionDays"][0]["date"])
            m_str = dt.strftime("%b")
            if m_str != last_month and wx - last_label_x >= 34:
                parts.append(f'<text x="{wx:.1f}" y="84" fill="{MUTED}" font-size="11">{m_str}</text>')
                last_month = m_str
                last_label_x = wx
        for di, d in enumerate(w["contributionDays"]):
            seen += 1
            wy = gy0 + di * step
            c = d["contributionCount"]
            if d["date"] in best_dates:
                parts.append(
                    f'<rect class="glow" style="animation-delay:{di * 0.14:.2f}s" '
                    f'x="{wx:.1f}" y="{wy:.1f}" width="{sq}" height="{sq}" rx="2" '
                    f'fill="{CORAL}" stroke="#FFE4E4" stroke-width="1"/>'
                )
            elif seen == total_days and c == 0:
                parts.append(
                    f'<rect class="today" x="{wx:.1f}" y="{wy:.1f}" width="{sq}" height="{sq}" rx="2" '
                    f'fill="{HEATMAP_PALETTE[0]}" stroke="{CORAL}" stroke-width="1.2"/>'
                )
            else:
                if c == 0 or max_c == 0:
                    lvl = 0
                else:
                    lvl = min(4, max(1, int(math.ceil((c / max_c) * 4))))
                parts.append(
                    f'<rect class="sq" style="animation-delay:{wi * 0.09:.2f}s" '
                    f'x="{wx:.1f}" y="{wy:.1f}" width="{sq}" height="{sq}" rx="2" fill="{HEATMAP_PALETTE[lvl]}"/>'
                )

    streak_css = (
        "@keyframes colSweep{0%,60%,100%{transform:scale(1) translateZ(0);opacity:1}69%{transform:scale(0.04) translateZ(0);opacity:.04}78%{transform:scale(1) translateZ(0);opacity:1}}"
        ".sq{transform-box:fill-box;transform-origin:center;animation:colSweep 11s cubic-bezier(.4,0,.2,1) infinite;will-change:transform,opacity;}"
        "@keyframes streakGlow{0%,100%{opacity:1}50%{opacity:.65}}"
        ".glow{animation:streakGlow 1.8s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
        "@keyframes todayBlink{0%,100%{opacity:1}50%{opacity:.22}}"
        ".today{animation:todayBlink 1.3s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
    )
    sx = 688
    parts.append(f'<text x="{sx}" y="46" fill="{RED}" font-size="21" font-weight="800">{data["total_contributions"]:,}</text>')
    parts.append(f'<text x="{sx}" y="63" fill="{MUTED}" font-size="12">in the last year</text>')
    cur_lbl = "day" if cur_streak == 1 else "days"
    long_lbl = "day" if longest == 1 else "days"
    parts.append(f'<text x="{sx}" y="106" fill="{TEXT}" font-size="21" font-weight="800">{cur_streak} {cur_lbl}</text>')
    parts.append(f'<text x="{sx}" y="123" fill="{MUTED}" font-size="12">current streak</text>')
    parts.append(f'<text x="{sx}" y="164" fill="{TEXT}" font-size="21" font-weight="800">{longest} {long_lbl}</text>')
    parts.append(f'<text x="{sx}" y="180" fill="{MUTED}" font-size="12">longest streak</text>')
    if best_range:
        parts.append(f'<text x="{sx}" y="194" fill="{MUTED}" font-size="11">{esc(best_range)}</text>')
    return svg_shell(840, 212, "".join(parts), extra_css=streak_css)


def build_title():
    css = "@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}.dot{animation:blink 1.8s ease-in-out infinite;}"
    body = (
        f'<rect class="dot" x="30" y="25" width="11" height="11" rx="2.5" fill="{RED}"/>'
        f'<text x="50" y="36" fill="{TEXT}" font-size="19" font-weight="800">projects</text>'
        f'<text x="150" y="36" fill="{MUTED}" font-size="15">gh repo list</text>'
    )
    return svg_shell(840, 62, body, extra_css=css, rx=14)


def build_repo(repo, card_idx=0):
    desc = repo["description"]
    if len(desc) > 50:
        desc = desc[:47].rstrip() + "..."
    shades = ["#FF4D4D", "#C94444", "#8C1A1A", "#5A1212"]
    css = (
        "@keyframes scanDot{0%,100%{opacity:.22;transform:scale(0.86) translateZ(0)}25%{opacity:1;transform:scale(1.08) translateZ(0)}55%{opacity:.35;transform:scale(1) translateZ(0)}}"
        ".led{transform-box:fill-box;transform-origin:center;animation:scanDot 2.0s cubic-bezier(.4,0,.2,1) infinite;will-change:transform,opacity;}"
        "@keyframes tagPulse{0%,100%{opacity:1}50%{opacity:.5}}"
        ".tag{animation:tagPulse 3.2s cubic-bezier(.4,0,.2,1) infinite;will-change:opacity;}"
    )
    phase = card_idx * 0.45
    dots = "".join(
        f'<rect class="led" style="animation-delay:{phase + i * 0.25:.2f}s" x="{342 + i * 12}" y="28" width="10" height="10" rx="2" fill="{shades[i]}"/>'
        for i in range(4)
    )
    book_icon = (
        '<path d="M26 25h11a1.5 1.5 0 0 1 1.5 1.5v13a1.5 1.5 0 0 1-1.5 1.5H27.5a2 2 0 0 0-2 2V26.5A1.5 1.5 0 0 1 26 25Z" '
        f'stroke="{MUTED}" stroke-width="1.4" fill="none"/>'
        f'<path d="M25.5 39.5h12.5" stroke="{MUTED}" stroke-width="1.3"/>'
    )
    raw_name = repo["name"]
    name_txt = raw_name if len(raw_name) <= 21 else raw_name[:18].rstrip("-_") + "..."
    pub_x = 48 + len(name_txt) * 10.2 + 10
    topics_x = 185 + len(fmt_num(repo["stars"])) * 8.5
    topics_svg = []
    cur_x = topics_x
    for ti, topic in enumerate(repo["topics"][:3]):
        t = topic[:12]
        if cur_x + len(t) * 7.8 > 392:
            break
        topics_svg.append(
            f'<text class="tag" style="animation-delay:{phase + ti * 0.35:.2f}s" '
            f'x="{cur_x:.1f}" y="128" fill="{TEXT}" font-size="12.5" font-weight="700">{esc(t)}</text>'
        )
        cur_x += len(t) * 7.8 + 14

    body = (
        f"{book_icon}"
        f'<text x="48" y="39" fill="{RED}" font-size="17" font-weight="800">{esc(name_txt)}</text>'
        f'<text x="{min(pub_x, 290):.1f}" y="39" fill="{MUTED}" font-size="12">Public</text>'
        f"{dots}"
        f'<text x="24" y="74" fill="{MUTED}" font-size="13">{esc(desc)}</text>'
        f'<circle cx="29" cy="123" r="5" fill="{RED}"/>'
        f'<text x="42" y="128" fill="{TEXT}" font-size="13" font-weight="700">{esc(repo["language"][:12])}</text>'
        f'<text x="148" y="128" fill="{TEXT}" font-size="13" font-weight="700">★ {esc(fmt_num(repo["stars"]))}</text>'
        f'{"".join(topics_svg)}'
    )
    return svg_shell(412, 154, body, extra_css=css, rx=14)


def build_link(label, icon_kind):
    if icon_kind == "github":
        icon = (
            f'<path transform="translate(52, 18) scale(0.95)" fill="{TEXT}" '
            'd="M12 .5a11.5 11.5 0 0 0-3.6 22.4c.6.1.8-.3.8-.6v-2.1c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1.1-.7.1-.7.1-.7 '
            '1.2.1 1.8 1.2 1.8 1.2 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.6-.3-5.3-1.3-5.3-5.8 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 '
            '0 0 1-.3 3.2 1.2a11 11 0 0 1 5.8 0c2.2-1.5 3.2-1.2 3.2-1.2.6 1.6.2 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.5-2.7 5.5-5.3 5.8.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A11.5 11.5 0 0 0 12 .5Z"/>'
        )
    else:
        icon = (
            f'<g transform="translate(50, 18)" stroke="{RED}" stroke-width="1.8" fill="none">'
            '<circle cx="11" cy="11" r="9.5"/>'
            '<ellipse cx="11" cy="11" rx="4.5" ry="9.5"/>'
            '<line x1="1.5" y1="11" x2="20.5" y2="11"/>'
            "</g>"
        )
    css = "@keyframes bar{0%,100%{opacity:.35}50%{opacity:1}}.bar{animation:bar 1.8s ease-in-out infinite;}"
    squares = "".join(
        f'<rect class="bar" style="animation-delay:{i * 0.14:.2f}s" x="{84 + i * 7.5:.1f}" y="44" width="5.2" height="3.6" rx="1" fill="{CORAL if i >= 5 else RED}"/>'
        for i in range(7)
    )
    body = (
        f"{icon}"
        f'<text x="84" y="36" fill="{TEXT}" font-size="18" font-weight="800">{esc(label)}</text>'
        f"{squares}"
    )
    return svg_shell(200, 62, body, extra_css=css, rx=14)


def build_push(total_contributions):
    css = (
        "@keyframes cmdType{0%,60%,100%{clip-path:inset(0 0 0 0);opacity:1}67%{clip-path:inset(0 100% 0 0);opacity:0}68%{clip-path:inset(0 100% 0 0);opacity:1}80%{clip-path:inset(0 0 0 0);opacity:1}}"
        ".cmd{animation:cmdType 11s cubic-bezier(.4,0,.2,1) infinite;will-change:clip-path,opacity;}"
        "@keyframes pushProg{0%,60%,100%{transform:scale(1) translateZ(0);opacity:1}68%{transform:scale(0) translateZ(0);opacity:0}76%{transform:scale(1.18) translateZ(0);opacity:1}83%{transform:scale(1) translateZ(0);opacity:1}}"
        ".w{transform-box:fill-box;transform-origin:center;animation:pushProg 11s cubic-bezier(.4,0,.2,1) infinite;will-change:transform,opacity;}"
        "@keyframes cur{0%,49%{opacity:1}50%,100%{opacity:0}}"
        ".cur{animation:cur 1.1s steps(2,end) infinite;will-change:opacity;}"
    )
    bars = []
    for i in range(44):
        s = 10.0
        x = 30 + i * 13.5
        y = 79
        color = CORAL if i >= 38 else RED
        bars.append(
            f'<rect class="w" style="animation-delay:{i * 0.032:.3f}s" '
            f'x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" rx="2.2" fill="{color}"/>'
        )
    c = f"{total_contributions:,}"
    body = (
        f'<text x="30" y="38" fill="{RED}" font-size="18" font-weight="800">$</text>'
        f'<text class="cmd" x="50" y="38" fill="{TEXT}" font-size="18" font-weight="800">git push origin main</text>'
        f'<rect class="cur" x="278" y="23" width="9" height="17" rx="1.5" fill="{RED}"/>'
        f'<text x="30" y="61" fill="{MUTED}" font-size="13.5">Writing objects: 100% ({c}/{c}), done.</text>'
        f'{"".join(bars)}'
        f'<text x="810" y="88" fill="{CORAL}" font-size="12.5" font-weight="700" text-anchor="end">Everything up-to-date</text>'
    )
    return svg_shell(840, 116, body, extra_css=css, rx=14)


LIGHT_COLORS = {
    BG: "#FFF9FC", BORDER: "#F2D5E4", TILE_BG: "#FFF0F7", TILE_BORDER: "#F5D9E8",
    TEXT: "#24131C", MUTED: "#755B68", RED: "#D81B6E", CORAL: "#F04D97",
    "#E81919": "#D81B6E", "#EB1E1E": "#D81B6E", "#EAE2E2": "#D9B8C8",
    "#F2796B": "#F06FA8", "#8F1111": "#8A1247", "#5E4646": "#7E5B6D",
    "#FFE4E4": "#4A0727", "#FFE6F2": "#4A0727",
    "#FF4D4D": "#FF4DA0", "#C94444": "#CC2E78", "#8C1A1A": "#8C1A52", "#5A1212": "#5A1236",
    "#61DAFB": "#0E7A96", "#38BDF8": "#0284C7", "#76B900": "#4D7A00",
}
LIGHT_AVATAR = ["#420822", "#680E38", "#8F144E", "#B81D66", "#DC3884", "#F06FA8", "#F8ACCE", "#FDE4EF"]
LIGHT_HEATMAP = ["#F7E4EE", "#F7B5D5", "#EE72AE", "#D42A79", "#8E104C"]


def to_light(name, svg):
    colors = dict(LIGHT_COLORS)
    if name == "sq-hero.svg":
        colors.update(zip(AVATAR_PALETTE, LIGHT_AVATAR))
    if name == "sq-streak.svg":
        colors.update(zip(HEATMAP_PALETTE, LIGHT_HEATMAP))
    out = re.sub(r"#[0-9A-Fa-f]{6}", lambda m: colors.get(m.group(0), m.group(0)), svg)
    if name == "sq-stats.svg":
        def _bar_pink(m):
            r = int(m.group(1), 16)
            b = min(255, int(r * 0.58))
            return f"#{r:02x}1e{b:02x}"
        out = re.sub(r"#([9a-f][0-9a-f])1111", _bar_pink, out)
    return out


def themed(md):
    return re.sub(
        r'<img src="\./assets/([\w-]+)\.svg"[^>]*/>',
        lambda m: f'<picture><source media="(prefers-color-scheme: light)" srcset="./assets/{m.group(1)}-light.svg" />{m.group(0)}</picture>',
        md,
    )


def write_readme(data):
    repos = data["featured"]
    repo_rows = []
    for row_start in range(0, len(repos), 2):
        pair = repos[row_start : row_start + 2]
        if not pair:
            continue
        links = []
        for offset, r in enumerate(pair):
            idx = row_start + offset
            links.append(
                f'<a href="{r["url"]}"><img src="./assets/sq-repo-{idx}.svg" width="49%" alt="{esc(r["name"])}" /></a>'
            )
        repo_rows.append('<p align="center">\n' + "\n".join(links) + "\n</p>")

    website = data["website"]
    if website and not website.startswith(("http://", "https://")):
        website = "https://" + website

    md = f"""<p align="center">
  <img src="./assets/sq-hero.svg" width="100%" alt="{esc(DISPLAY_NAME)}, drawn in red squares" />
</p>

<p align="center">
  <img src="./assets/sq-about.svg" width="100%" alt="About {esc(DISPLAY_NAME)}, as a git log" />
</p>

<p align="center">
  <img src="./assets/sq-stack.svg" width="100%" alt="Languages and tools" />
</p>

<p align="center">
  <img src="./assets/sq-stats.svg" width="100%" alt="Stats and languages" />
</p>

<p align="center">
  <img src="./assets/sq-streak.svg" width="100%" alt="Contribution streak heatmap" />
</p>

<p align="center">
  <img src="./assets/sq-title.svg" width="100%" alt="Projects" />
</p>

{chr(10).join(repo_rows)}

<p align="center">
  <a href="https://github.com/{USERNAME}"><img src="./assets/sq-link-github.svg" width="24%" alt="GitHub" /></a>
  <a href="{website}"><img src="./assets/sq-link-website.svg" width="24%" alt="Website" /></a>
</p>

<p align="center">
  <img src="./assets/sq-push.svg" width="100%" alt="git push origin main" />
</p>
"""
    Path("README.md").write_text(themed(md), encoding="utf-8")


def main():
    OUT_DIR.mkdir(exist_ok=True)
    data = fetch_github_data()
    cur_streak, longest, best_range, best_month, best_dates = compute_streaks(data["weeks"])
    files = {
        "sq-hero.svg": build_hero(data),
        "sq-about.svg": build_about(data, longest, best_month),
        "sq-stack.svg": build_stack(),
        "sq-stats.svg": build_stats(data),
        "sq-streak.svg": build_streak(data, cur_streak, longest, best_range, best_dates),
        "sq-title.svg": build_title(),
        "sq-link-github.svg": build_link("GitHub", "github"),
        "sq-link-website.svg": build_link("Website", "web"),
        "sq-push.svg": build_push(data["total_contributions"]),
    }
    for i, repo in enumerate(data["featured"]):
        files[f"sq-repo-{i}.svg"] = build_repo(repo, card_idx=i)
    for fname, content in files.items():
        (OUT_DIR / fname).write_text(content, encoding="utf-8")
        light_name = fname.replace(".svg", "-light.svg")
        (OUT_DIR / light_name).write_text(to_light(fname, content), encoding="utf-8")
    write_readme(data)
    print(f"Generated {len(files)} SVGs in {OUT_DIR}/ and updated README.md for @{USERNAME}")


if __name__ == "__main__":
    main()