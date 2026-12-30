"""Rebuild only the shared sections of the public profile."""
import json
import re
from pathlib import Path

data = json.loads(Path("portfolio.json").read_text())
file = Path("README.md")
md = file.read_text()
owner = "https://github.com/Danielle-Respes/"
raw = "https://raw.githubusercontent.com/Danielle-Respes/"

def section(start, end, replacement):
    global md
    a = md.index(start) + len(start)
    b = md.index(end, a)
    md = md[:a] + replacement + md[b:]

def clean(s):
    if not isinstance(s, str) or not s.strip() or any(c in s for c in "\r\n|<>"):
        raise ValueError(f"Expected nonempty text without HTML or table separators: {s!r}")
    return s

def check(p):
    if not re.fullmatch(r"[\w.-]+", p["repo"]):
        raise ValueError("Invalid repository")
    for k in ("image", "preview", "report"):
        if k in p and (not re.fullmatch(r"[\w./-]+",p[k]) or ".." in p[k]):
            raise ValueError(f"Invalid path for {k}")
    return owner + p["repo"]

certs = " · ".join(map(clean,data["certifications"]))
if not certs:
    raise ValueError("Missing certifications")
section('<p align="center">\n  <strong>', '</strong>', certs)
if 'https://danielle-respes.github.io/' not in md:
    md = md.replace('## About Me', '<p align="center"><a href="https://danielle-respes.github.io/"><strong>View my illustrated security portfolio</strong></a></p>\n\n## About Me',1)
lab = data["lab"]
url = check(lab)
section("## Current Project\n\n","**Phase 0",f"""### [{clean(lab['title'])} — AI Honeypot & STIG Capstone]({url})

**{clean(lab['status'])} · Started {clean(lab['started'])} · Personal educational capstone**

""")
section("**Phase 0 — Honeypot Architecture**\n\n","**Project scope",f"""<p align="center">
  <a href="{url}/blob/main/{lab['image']}">
    <img width="680" src="{raw}{lab['repo']}/main/{lab['preview']}" alt="Cyber Range Phase 0 reference design for Windows 11, MySQL and endpoint monitoring." />
  </a>
</p>

*Cyber Range instructional architecture · Reference design · [View full-size diagram]({url}/blob/main/{lab['image']})*

""")
section("**Progress (","\n---",f"""{clean(lab['date'])}):** {clean(lab['progress'])}

[Explore the architecture, research question and project progress]({url})
""")
for name, heading in [('upcoming','Upcoming Projects'),('projects','Recent Labs & Threat Hunts')]:
    rows = []
    seen = set()
    for p in data[name]:
        title = clean(p["title"])
        key = p.get("repo",title)
        if key in seen or type(p["featured"]) is not bool:
            raise ValueError(f"Duplicate project or invalid featured value: {key}")
        seen.add(key)
        summary = clean(p["summary"])
        link = f"**{title}**"
        if name == "projects":
            url = check(p)
            link = f"[{link}]({url})"
            if "report" in p:
                summary += f" [Final Hunt Report]({url}/blob/main/{p['report']})"
            if "image" in p:
                summary += f" · [Graphic]({url}/blob/main/{p['image']})"
            if not isinstance(p["status"], list) or not p["status"]:
                raise ValueError("Add at least one status")
            status = "<br/>".join(f"**{clean(s)}**" for s in p["status"])
        else:
            status = f"**{clean(p['status'])}**"
        rows.append(f"| {link} | {summary} | {status} |")
    start = md.index("## "+heading+"\n")
    bar = "| :--- | :--- | :--- |\n"
    end = md.index("\n---",start)
    prefix = md[start:md.index(bar,start)]+bar
    # Keep independently maintained profile entries outside this feed.
    if name == "projects":
        manual = [line for line in md[start:end].splitlines() if line.startswith("| [") and "/Threat-Hunt-" not in line]
        rows.extend(manual)
    section(prefix,"\n---","\n".join(rows)+"\n")
file.write_text(md)
