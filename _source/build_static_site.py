#!/usr/bin/env python3
"""
Builds the HeFESTo website.

The text of each page is a markdown file in this folder. The finished pages are written
into the folder above it, which is the checkout of the gh-pages branch that GitHub serves.
Figures and logos are not built: they live once, in images/ and logo/ of the folder above.

    python3 build_static_site.py             builds into the folder above
    python3 build_static_site.py <folder>    builds into <folder> instead

Dependencies: markdown  (pip install markdown)
"""

import json
import os
import re
import shutil
import sys

try:
    import markdown
except ImportError:
    sys.exit("Missing dependency. Run:  pip install markdown")

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = HERE
# The finished pages go into the folder above this one (or the folder named on the command line)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)


# --------------------------------------------------------------------------
# Frontmatter
# --------------------------------------------------------------------------
def split_frontmatter(text):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end]
    body = text[end + 4:]
    meta = {}
    for line in raw.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, body


# --------------------------------------------------------------------------
# Code fences are protected from all component rewriting
# --------------------------------------------------------------------------
FENCE = re.compile(r"^([ \t]*)(```+)([^\n]*)\n(.*?)^[ \t]*\2[ \t]*$", re.S | re.M)


def dedent(text):
    lines = text.split("\n")
    ind = [len(l) - len(l.lstrip()) for l in lines if l.strip()]
    n = min(ind) if ind else 0
    return "\n".join(l[n:] if l.strip() else "" for l in lines)


def protect_fences(text):
    store = []

    def sub(m):
        pad, info, code = m.group(1), m.group(3).strip(), dedent(m.group(4))
        # Mintlify allows "```text control" (lang + filename). Keep lang only,
        # but remember the title so we can show it.
        parts = info.split(None, 1)
        lang = parts[0] if parts else ""
        title = parts[1] if len(parts) > 1 else ""
        store.append((lang, title, code))
        return f"{pad}\x00FENCE{len(store) - 1}\x00"

    return FENCE.sub(sub, text), store


def restore_fences(html, store):
    def sub(m):
        lang, title, code = store[int(m.group(1))]
        code = (code.replace("&", "&amp;").replace("<", "&lt;")
                    .replace(">", "&gt;"))
        head = f'<div class="code-title">{title}</div>' if title else ""
        cls = f' class="language-{lang}"' if lang else ""
        return f'<div class="codeblock">{head}<pre><code{cls}>{code}</code></pre></div>'

    return re.sub(r"\x00FENCE(\d+)\x00", sub, html)


# --------------------------------------------------------------------------
# Attribute parsing for JSX-ish tags
# --------------------------------------------------------------------------
ATTR = re.compile(r'(\w+)\s*=\s*(?:"([^"]*)"|\{([^}]*)\})')


def attrs(s):
    return {m.group(1): (m.group(2) if m.group(2) is not None else m.group(3))
            for m in ATTR.finditer(s or "")}


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# --------------------------------------------------------------------------
# Link rewriting:  /guides/input  ->  guides-input.html
# --------------------------------------------------------------------------
def href_to_file(h):
    if not h:
        return "#"
    if h.startswith(("http://", "https://", "#", "mailto:")):
        return h
    h, _, anchor = h.lstrip("/").partition("#")     # /citation#applications -> citation.html#applications
    if not h:
        h = "index"
    return h.replace("/", "-") + ".html" + ("#" + anchor if anchor else "")


def rewrite_md_links(text):
    text = re.sub(r"\]\((/[^)\s]*)\)", lambda m: "](" + href_to_file(m.group(1)) + ")", text)
    # asset paths in raw <img src="/images/..."> stay relative to the flat output dir
    return re.sub(r'src="/(images|logo)/', r'src="\1/', text)


# --------------------------------------------------------------------------
# Component conversion.  Innermost-first so nesting works.
# --------------------------------------------------------------------------
CALLOUTS = {"Info": "info", "Note": "note", "Warning": "warning",
            "Tip": "tip", "Check": "check", "Danger": "danger"}

ICONS = {"info": "i", "note": "&#9679;", "warning": "!", "tip": "&#9788;",
         "check": "&#10003;", "danger": "!"}


def convert_components(text):
    # JSX comments
    text = re.sub(r"\{/\*.*?\*/\}", "", text, flags=re.S)

    # Self-closing Card
    def card_self(m):
        a = attrs(m.group(1))
        return _card(a, "")

    text = re.sub(r"<Card\b([^>]*?)/>", card_self, text)

    # Repeatedly convert innermost paired tags
    paired = (r"<(Card|Accordion|AccordionGroup|CardGroup|Steps|Step|Frame|"
              r"Info|Note|Warning|Tip|Check|Danger|Tabs|Tab|Columns)"
              r"\b([^>]*)>((?:(?!<(?:Card|Accordion|AccordionGroup|CardGroup|Steps|Step|"
              r"Frame|Info|Note|Warning|Tip|Check|Danger|Tabs|Tab|Columns)\b)[\s\S])*?)</\1>")

    for _ in range(30):
        new = re.sub(paired, _paired, text)
        if new == text:
            break
        text = new
    return text


def _card(a, body):
    title = esc(a.get("title", ""))
    if a.get("href"):
        head = f'<a class="card-title" href="{href_to_file(a["href"])}">{title}</a>'
        cls = "card card-link"
    else:
        head = f'<div class="card-title">{title}</div>'
        cls = "card"
    return (f'\n\n<div class="{cls}" markdown="1">\n{head}\n\n{body}\n</div>\n\n')


def _indent_like(m, replacement):
    """Re-indent a replacement block to the indentation the original tag sat at,
    so that outer components still see a consistent indentation level."""
    line_start = m.string.rfind("\n", 0, m.start()) + 1
    pad = m.string[line_start:m.start()]
    if not pad.strip() == "" or not pad:
        return replacement
    return "\n".join(pad + l if l.strip() else "" for l in replacement.split("\n"))


def _paired(m):
    name, raw, body = m.group(1), m.group(2), dedent(m.group(3))
    a = attrs(raw)
    return _indent_like(m, _render(name, a, body))


def _render(name, a, body):

    if name == "Card":
        return _card(a, body)

    if name in CALLOUTS:
        k = CALLOUTS[name]
        return f'\n\n<div class="callout callout-{k}" markdown="1">\n{body}\n</div>\n\n'

    if name in ("CardGroup", "Columns"):
        cols = a.get("cols", "2")
        return f'\n\n<div class="cardgroup cols-{cols}" markdown="1">\n{body}\n</div>\n\n'

    if name == "AccordionGroup":
        return f'\n\n<div class="accordions" markdown="1">\n{body}\n</div>\n\n'

    if name == "Accordion":
        return (f'\n\n<div class="accordion" markdown="1">\n'
                f'<div class="accordion-title">{esc(a.get("title", ""))}</div>\n\n'
                f'{body}\n</div>\n\n')

    if name == "Steps":
        return f'\n\n<div class="steps" markdown="1">\n{body}\n</div>\n\n'

    if name == "Step":
        return (f'\n\n<div class="step" markdown="1">\n'
                f'<div class="step-title">{esc(a.get("title", ""))}</div>\n\n'
                f'{body}\n</div>\n\n')

    if name == "Frame":
        cap = a.get("caption", "")
        capm = f'<figcaption>{esc(cap)}</figcaption>' if cap else ""
        return f'\n\n<figure class="frame" markdown="1">\n{body}\n{capm}</figure>\n\n'

    if name == "Tab":
        # a marker only; search.js gathers what follows it into a panel
        return f'\n\n<div class="tab-start" data-title="{esc(a.get("title", ""))}"></div>\n\n{body}\n\n'

    if name == "Tabs":
        return f'\n\n{body}\n\n<div class="tab-end"></div>\n\n'

    return body


# --------------------------------------------------------------------------
# Navigation
# --------------------------------------------------------------------------
NAV = [("HeFESTo", ["index", "install", "run", "plotting", "compositions", "workshop"]),
       ("Parameter sets", ["parameter-sets"]),
       ("Lookup tables", ["tables", "figures"]),
       ("About", ["history", "citation"])]


def load_nav():
    return {}, NAV


# --------------------------------------------------------------------------
# Page shell
# --------------------------------------------------------------------------
CSS = """
:root{
  --brand:#9A3412; --brand-light:#EA9A5C; --brand-dark:#5C1D08;
  --bg:#ffffff; --surface:#ffffff; --fg:#1f2328; --muted:#5b6470; --line:#e6e8eb;
  --sidebar:#fbfaf9; --code-bg:#f6f7f8; --hover:#f0edeb; --active:#fbeae0;
  --figure-bg:#fbfaf9; --logo-pad:0;
}
@media (prefers-color-scheme:dark){
  :root{
    --brand:#EA9A5C; --brand-light:#F3B77F; --brand-dark:#F5D6BE;
    --bg:#15171a; --surface:#1c1f23; --fg:#e6e8eb; --muted:#9aa4b0; --line:#2c3138;
    --sidebar:#181b1f; --code-bg:#1f2329; --hover:#24282e; --active:#3a2415;
    --figure-bg:#f4f2f0; --logo-pad:3px;
  }
  /* Matplotlib figures and the ink-drawing logo are dark-on-transparent.
     Keep their panels light so they stay legible. */
  figure.frame{background:var(--figure-bg)}
  header.top .brand img{background:#fff;border-radius:6px}
  .codeblock pre{background:var(--code-bg)}
  tr:nth-child(even) td{background:#1a1d21}
  img[src$=".png"]{filter:none}
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);
  font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased}
a{color:var(--brand);text-decoration:none}
a:hover{text-decoration:underline}

header.top{position:sticky;top:0;z-index:50;background:var(--surface);border-bottom:1px solid var(--line);
  display:flex;align-items:center;gap:18px;padding:0 24px;height:60px}
header.top .brand{display:flex;align-items:center;gap:10px}
header.top .brand img{height:36px;width:auto;display:block}
header.top .brand b{font-weight:700;font-size:19px;color:var(--brand-dark);letter-spacing:-.015em}
header.top .brand span{font-weight:400;color:var(--muted);font-size:13px;
  border-left:1px solid var(--line);padding-left:10px}
header.top .spacer{flex:1}
header.top .ghlink{font-size:14px;color:var(--muted);white-space:nowrap}
header.top .ghlink:hover{color:var(--brand)}
@media (max-width:560px){header.top .brand span{display:none}}

.search{position:relative;width:290px;max-width:38vw}
.search input{width:100%;padding:7px 12px;border:1px solid var(--line);border-radius:8px;
  background:var(--surface);color:var(--fg);font-size:14px;font-family:inherit;outline:none}
.search input:focus{border-color:var(--brand-light);box-shadow:0 0 0 3px rgba(234,154,92,.18)}
.search input::placeholder{color:var(--muted)}
#results{display:none;position:absolute;top:calc(100% + 6px);right:0;width:440px;max-width:82vw;
  max-height:min(62vh,460px);overflow-y:auto;background:var(--surface);
  border:1px solid var(--line);border-radius:10px;box-shadow:0 8px 28px rgba(0,0,0,.14);
  padding:6px;z-index:60}
#results.open{display:block}
a.sr{display:block;padding:9px 11px;border-radius:7px;color:inherit;text-decoration:none}
a.sr:hover,a.sr.on{background:var(--hover);text-decoration:none}
.sr-t{display:block;font-weight:600;font-size:14.5px;color:var(--brand-dark)}
.sr-s{display:block;font-size:13px;color:var(--muted);line-height:1.45;margin-top:2px}
.sr-empty{padding:14px 12px;font-size:14px;color:var(--muted)}
@media (max-width:820px){.search{width:170px}}
.menu-btn{display:none;background:none;border:1px solid var(--line);border-radius:6px;
  padding:6px 10px;cursor:pointer;font-size:15px}

.layout{display:grid;grid-template-columns:270px minmax(0,1fr) 200px;gap:0;
  max-width:1440px;margin:0 auto}

nav.side{border-right:1px solid var(--line);background:var(--sidebar);
  padding:28px 18px 80px;position:sticky;top:60px;height:calc(100vh - 60px);overflow-y:auto}
nav.side .grp{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;
  color:var(--muted);margin:22px 0 8px;padding-left:10px}
nav.side .grp:first-child{margin-top:0}
nav.side a{display:block;padding:6px 10px;border-radius:6px;color:var(--fg);font-size:14.5px}
nav.side a:hover{background:var(--hover);text-decoration:none}
nav.side a.active{background:var(--active);color:var(--brand-dark);font-weight:600}

main{padding:44px 52px 100px;min-width:0}
.tabbar{display:flex;flex-wrap:wrap;gap:8px;margin:28px 0 10px;border-bottom:2px solid var(--line)}
.tabbar button{font:inherit;font-weight:600;padding:9px 18px;border:1px solid var(--line);
  border-bottom:none;border-radius:8px 8px 0 0;background:var(--figure-bg);color:var(--muted);cursor:pointer}
.tabbar button.on{background:var(--brand-dark);color:#fff;border-color:var(--brand-dark)}
main .building{background:#ffe08a;color:#3a2a00;border:1px solid #b8860b;border-radius:8px;
  padding:10px 14px;margin:0 0 24px;font-weight:600}
main h1{font-size:34px;line-height:1.2;letter-spacing:-.02em;margin:0 0 8px}
main .lede{color:var(--muted);font-size:18px;margin:0 0 34px}
main h2{font-size:24px;letter-spacing:-.01em;margin:44px 0 12px;padding-top:8px}
main h3{font-size:18.5px;margin:30px 0 10px}
main h4{font-size:16px;margin:22px 0 8px}
main p{margin:14px 0}
main ul,main ol{margin:14px 0;padding-left:24px}
main li{margin:6px 0}
main hr{border:0;border-top:1px solid var(--line);margin:36px 0}
main blockquote{border-left:3px solid var(--brand-light);margin:16px 0;padding:2px 16px;color:var(--muted)}

table{border-collapse:collapse;width:100%;margin:20px 0;font-size:14.5px;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
th{background:var(--sidebar);font-weight:600}
tr:nth-child(even) td{background:var(--sidebar)}

code{background:var(--code-bg);border:1px solid var(--line);border-radius:4px;
  padding:1.5px 5px;font-size:13.5px;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.codeblock{margin:18px 0;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.code-title{background:var(--sidebar);border-bottom:1px solid var(--line);
  padding:7px 14px;font-size:12.5px;color:var(--muted);
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.codeblock pre{margin:0;padding:14px 16px;overflow-x:auto;background:var(--code-bg);max-height:640px}
.codeblock code{background:none;border:0;padding:0;font-size:13px;line-height:1.6}

.callout{position:relative;margin:20px 0;padding:14px 16px 14px 46px;border-radius:8px;
  border:1px solid var(--line);background:var(--sidebar)}
.callout>:first-child{margin-top:0}
.callout>:last-child{margin-bottom:0}
.callout::before{position:absolute;left:15px;top:15px;width:20px;height:20px;border-radius:50%;
  display:grid;place-items:center;font-size:12px;font-weight:700;color:#fff;font-style:normal}
.callout-info{background:#f2f8fd;border-color:#cfe3f5}
.callout-info::before{content:"i";background:#2f7fd1}
.callout-note{background:#f8f8f9;border-color:#e0e2e6}
.callout-note::before{content:"\\25CF";background:#6b7280;font-size:9px}
.callout-warning{background:#fdf6ec;border-color:#f0dcbd}
.callout-warning::before{content:"!";background:#c2820c}
.callout-tip{background:#f1faf3;border-color:#cbe9d4}
.callout-tip::before{content:"\\2731";background:#2f9e5a;font-size:11px}
.callout-check{background:#f1faf3;border-color:#cbe9d4}
.callout-check::before{content:"\\2713";background:#2f9e5a}
.callout-danger{background:#fdf2f2;border-color:#f3d2d2}
.callout-danger::before{content:"!";background:#c53030}

.cardgroup{display:grid;gap:14px;margin:20px 0}
.cardgroup.cols-2{grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.cardgroup.cols-3{grid-template-columns:repeat(auto-fit,minmax(190px,1fr))}
.card{border:1px solid var(--line);border-radius:10px;padding:16px 18px;
  background:var(--surface);font-size:14.5px;color:var(--muted);
  transition:border-color .12s,box-shadow .12s}
.card-link:hover{border-color:var(--brand-light);box-shadow:0 2px 10px rgba(0,0,0,.05)}
.card>:first-child{margin-top:0}
.card>:last-child{margin-bottom:0}
.card-title{display:block;font-weight:650;color:var(--brand-dark);margin-bottom:5px;font-size:15.5px}
a.card-title:hover{text-decoration:none;color:var(--brand)}
.card-link .card-title::after{content:" \\2192";color:var(--brand-light)}

.accordion{border:1px solid var(--line);border-left:3px solid var(--brand-light);
  border-radius:8px;margin:12px 0;background:var(--surface);padding:14px 18px;font-size:15px}
.accordion-title{font-weight:650;font-size:15.5px;color:var(--brand-dark);margin-bottom:6px}
.accordions .accordion:first-of-type{margin-top:16px}
.accordion>:last-child{margin-bottom:0}

.steps{counter-reset:st;margin:22px 0}
.step{counter-increment:st;position:relative;padding:0 0 22px 44px;
  border-left:2px solid var(--line);margin-left:14px}
.step:last-child{border-left-color:transparent;padding-bottom:4px}
.step::before{content:counter(st);position:absolute;left:-15px;top:-3px;width:28px;height:28px;
  border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;
  font-size:13.5px;font-weight:700}
.step-title{font-weight:650;font-size:16.5px;margin:1px 0 4px}
.step>:last-child{margin-bottom:0}

figure.frame{margin:22px 0;border:1px solid var(--line);border-radius:10px;padding:12px;
  background:var(--sidebar);text-align:center}
figure.frame img{max-width:100%;height:auto;border-radius:6px;display:inline-block}
figure.frame p{margin:0}
figure.frame figcaption{font-size:13px;color:var(--muted);margin-top:9px;text-align:center;
  line-height:1.5}

aside.toc{padding:44px 20px;position:sticky;top:60px;height:calc(100vh - 60px);
  overflow-y:auto;font-size:13.5px}
aside.toc .t{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;
  color:var(--muted);margin-bottom:10px}
aside.toc a{display:block;padding:4px 0;color:var(--muted);line-height:1.4}
aside.toc a:hover{color:var(--brand)}
aside.toc a.lvl3{padding-left:12px;font-size:13px}

.pager{display:flex;justify-content:space-between;gap:14px;margin-top:56px;
  padding-top:24px;border-top:1px solid var(--line)}
.pager a{flex:1;border:1px solid var(--line);border-radius:9px;padding:12px 16px}
.pager a:hover{border-color:var(--brand-light);text-decoration:none}
.pager .lbl{display:block;font-size:12px;color:var(--muted)}
.pager .nxt{text-align:right}

footer.foot{border-top:1px solid var(--line);padding:34px 52px 48px;color:var(--muted);
  font-size:13.5px;max-width:1440px;margin:0 auto}
footer.foot .cols{display:flex;flex-wrap:wrap;gap:52px;margin-bottom:26px}
footer.foot h4{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;
  color:var(--muted);margin:0 0 9px}
footer.foot ul{list-style:none;margin:0;padding:0}
footer.foot li{margin:5px 0}
footer.foot .credit{border-top:1px solid var(--line);padding-top:18px;line-height:1.7}

@media (max-width:1100px){
  .layout{grid-template-columns:260px minmax(0,1fr)}
  aside.toc{display:none}
}
@media (max-width:820px){
  .layout{grid-template-columns:1fr}
  .menu-btn{display:block}
  nav.side{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line);display:none}
  nav.side.open{display:block}
  main{padding:28px 20px 70px}
  main h1{font-size:28px}
  footer.foot{padding:22px 20px}
}
"""

SHELL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} &middot; HeFESTo</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="style.css">
<link rel="icon" type="image/png" href="logo/hefestologo-digital.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
</head>
<body>
<header class="top">
  <button class="menu-btn" onclick="document.querySelector('nav.side').classList.toggle('open')">&#9776;</button>
  <a class="brand" href="index.html"><img src="logo/hefestologo-digital.png" alt=""><b>HeFESTo</b><span>documentation</span></a>
  <div class="spacer"></div>
  <div class="search">
    <input id="q" type="search" placeholder="Search&nbsp;&nbsp;/" autocomplete="off"
      aria-label="Search documentation" aria-expanded="false" aria-controls="results">
    <div id="results" role="listbox" aria-label="Search results"></div>
  </div>
  <a class="ghlink" href="tables.html">Lookup tables</a>
  <a class="ghlink" href="https://github.com/stixrude/HeFESToRepository">GitHub &#8599;</a>
</header>
<div class="layout">
  <nav class="side">{nav}</nav>
  <main>
    <p class="building">{notice}</p>
    <h1>{title}</h1>
    {lede}
    {body}
    {pager}
  </main>
  <aside class="toc"><div class="t">On this page</div>{toc}</aside>
</div>
<footer class="foot">
  <div class="cols">
    <div>
      <h4>Code and data</h4>
      <ul>
        <li><a href="https://github.com/stixrude/HeFESToRepository">Source repository</a></li>
        <li><a href="parameter-sets.html">Parameter sets</a></li>
        <li><a href="tables.html">Lookup tables</a></li>
      </ul>
    </div>
    <div>
      <h4>Authors</h4>
      <ul>
        <li><a href="https://sites.epss.ucla.edu/stixrude/">Stixrude Group, UCLA</a></li>
        <li><a href="https://sites.epss.ucla.edu/lithgow-bertelloni/">Lithgow-Bertelloni Group, UCLA</a></li>
        <li><a href="https://epss.ucla.edu/">EPSS, UCLA</a></li>
      </ul>
    </div>
    <div>
      <h4>Documentation</h4>
      <ul>
        <li><a href="install.html">Install</a></li>
        <li><a href="run.html">Run</a></li>
        <li><a href="citation.html">Citation and license</a></li>
      </ul>
    </div>
    <div>
      <h4>Contact</h4>
      <ul>
        <li><a href="mailto:lstixrude@epss.ucla.edu">lstixrude@epss.ucla.edu</a></li>
        <li><a href="mailto:clb@epss.ucla.edu">clb@epss.ucla.edu</a></li>
      </ul>
    </div>
  </div>
  <div class="credit">
    <strong>HeFESTo</strong> &mdash; Helmholtz Free Energy Self-consistent Thermodynamics.
    Developed by Lars Stixrude and Carolina Lithgow-Bertelloni (2005&ndash;), Department of
    Earth, Planetary and Space Sciences, University of California, Los Angeles.<br>
    Please cite Stixrude &amp; Lithgow-Bertelloni 2005, 2011, 2022 and 2024, plus the paper
    specifying the parameter set used. See <a href="citation.html">Citation and license</a>.
  </div>
</footer>
<script src="search-index.js"></script>
<script src="search.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{{delimiters:[
    {{left:'$$',right:'$$',display:true}},
    {{left:'$',right:'$',display:false}}],throwOnError:false}})"></script>
</body>
</html>
"""


SEARCH_JS = r"""
(function () {
  var INDEX = null, sel = -1, hits = [];

  function load() {
    if (INDEX) return Promise.resolve(INDEX);
    INDEX = window.SEARCH_INDEX || [];
    return Promise.resolve(INDEX);
  }

  function tokens(s) {
    return s.toLowerCase().split(/[^a-z0-9_.]+/).filter(function (t) { return t.length > 1; });
  }

  function score(rec, qs) {
    var s = 0;
    for (var i = 0; i < qs.length; i++) {
      var q = qs[i];
      if (rec.t.indexOf(q) !== -1) s += 40;
      if (rec.h.indexOf(q) !== -1) s += 12;
      if (rec.d.indexOf(q) !== -1) s += 8;
      var n = rec.b.split(q).length - 1;
      if (n) s += Math.min(n, 6);
      else if (rec.t.indexOf(q) === -1 && rec.h.indexOf(q) === -1 && rec.d.indexOf(q) === -1)
        return 0;
    }
    return s;
  }

  function snippet(rec, q) {
    var i = rec.b.indexOf(q);
    if (i === -1) return rec.d.slice(0, 120);
    var a = Math.max(0, i - 45), b = Math.min(rec.b.length, i + 85);
    return (a ? '…' : '') + rec.b.slice(a, b).trim() + (b < rec.b.length ? '…' : '');
  }

  function esc(s) {
    return s.replace(/[&<>]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c];
    });
  }

  function render(box, q) {
    if (!hits.length) {
      box.innerHTML = '<div class="sr-empty">No matches for “' + esc(q) + '”</div>';
      box.classList.add('open');
      return;
    }
    box.innerHTML = hits.map(function (h, i) {
      return '<a class="sr' + (i === sel ? ' on' : '') + '" role="option" href="' + h.u + '">' +
             '<span class="sr-t">' + esc(h.t) + '</span>' +
             '<span class="sr-s">' + esc(h.s) + '</span></a>';
    }).join('');
    box.classList.add('open');
  }

  function init() {
    var input = document.getElementById('q');
    var box = document.getElementById('results');
    if (!input || !box) return;

    function close() {
      box.classList.remove('open');
      input.setAttribute('aria-expanded', 'false');
      sel = -1;
    }

    function run() {
      var q = input.value.trim();
      if (q.length < 2) { close(); return; }
      load().then(function (idx) {
        var qs = tokens(q);
        if (!qs.length) { close(); return; }
        hits = idx.map(function (rec) { return { rec: rec, sc: score(rec, qs) }; })
                  .filter(function (x) { return x.sc > 0; })
                  .sort(function (a, b) { return b.sc - a.sc; })
                  .slice(0, 8)
                  .map(function (x) {
                    return { u: x.rec.u, t: x.rec.T, s: snippet(x.rec, qs[0]) };
                  });
        sel = -1;
        input.setAttribute('aria-expanded', 'true');
        render(box, q);
      });
    }

    input.addEventListener('input', run);
    input.addEventListener('focus', function () { if (input.value.trim().length > 1) run(); });

    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(); input.blur(); return; }
      if (!box.classList.contains('open') || !hits.length) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = (sel + 1) % hits.length; }
      else if (e.key === 'ArrowUp') { e.preventDefault(); sel = (sel - 1 + hits.length) % hits.length; }
      else if (e.key === 'Enter' && sel >= 0) { e.preventDefault(); location.href = hits[sel].u; return; }
      else return;
      render(box, input.value);
      var on = box.querySelector('.sr.on');
      if (on) on.scrollIntoView({ block: 'nearest' });
    });

    document.addEventListener('click', function (e) {
      if (!box.contains(e.target) && e.target !== input) close();
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && document.activeElement !== input &&
          !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) {
        e.preventDefault();
        input.focus();
      }
    });
  }

  if (document.readyState === 'loading')
    document.addEventListener('DOMContentLoaded', init);
  else init();
})();

// Tabs: each <div class="tab-start" data-title="..."> opens a panel that runs to the next
// marker; one panel is shown at a time. A link to a heading inside a hidden panel opens it.
(function(){
  var starts = document.querySelectorAll('main .tab-start');
  if (!starts.length) return;
  var bar = document.createElement('div'); bar.className = 'tabbar';
  starts[0].parentNode.insertBefore(bar, starts[0]);
  var panels = [];
  function show(i){
    panels.forEach(function(p, k){ p.hidden = (k !== i); bar.children[k].classList.toggle('on', k === i); });
  }
  Array.prototype.forEach.call(starts, function(s){
    var p = document.createElement('div'); p.className = 'tabpanel';
    var n = s.nextSibling;
    while (n && !(n.nodeType === 1 && (n.classList.contains('tab-start') || n.classList.contains('tab-end')))) {
      var next = n.nextSibling; p.appendChild(n); n = next;
    }
    s.parentNode.insertBefore(p, s);
    var b = document.createElement('button'); b.type = 'button';
    b.textContent = s.getAttribute('data-title');
    var i = panels.length;
    b.addEventListener('click', function(){ show(i); });
    bar.appendChild(b); panels.push(p); s.parentNode.removeChild(s);
  });
  function fromHash(){
    var id = decodeURIComponent(location.hash.slice(1)); if (!id) return false;
    var el = document.getElementById(id); if (!el) return false;
    for (var k = 0; k < panels.length; k++) {
      if (panels[k].contains(el)) { show(k); el.scrollIntoView(); return true; }
    }
    return false;
  }
  var first = 0, plat = (navigator.platform || '') + ' ' + (navigator.userAgent || '');
  for (var k = 0; k < bar.children.length; k++) {
    var t = bar.children[k].textContent;
    if ((/Win/.test(plat) && t === 'Windows') || (/Linux/.test(plat) && !/Android/.test(plat) && t === 'Linux')) first = k;
  }
  show(first); fromHash();
  window.addEventListener('hashchange', fromHash);
})();
"""


def slugify(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[^\w\s-]", "", s).strip().lower()
    return re.sub(r"[\s_]+", "-", s)


def build():
    cfg, groups = load_nav()
    order = [p for _, pages in groups for p in pages]

    # ------------------------------------------------- convert every page
    pages = {}
    for page in order:
        path = os.path.join(SRC, page + ".md")
        if not os.path.exists(path):
            path = os.path.join(SRC, page + ".mdx")
        if not os.path.exists(path):
            print(f"  ! missing {page}.mdx — skipped")
            continue
        with open(path) as f:
            raw = f.read()

        meta, body = split_frontmatter(raw)
        body, fences = protect_fences(body)
        body = convert_components(body)
        body = rewrite_md_links(body)

        html = markdown.markdown(
            body,
            extensions=["tables", "md_in_html", "attr_list", "sane_lists"],
        )
        html = restore_fences(html, fences)
        html = html.replace(' markdown="1"', "")

        # heading anchors + toc
        toc = []

        def anchor(m):
            lvl, txt = m.group(1), m.group(2)
            sid = slugify(txt)
            toc.append((lvl, txt, sid))
            return f'<h{lvl} id="{sid}">{txt}</h{lvl}>'

        html = re.sub(r"<h([23])>(.*?)</h\1>", anchor, html, flags=re.S)

        pages[page] = {
            "title": meta.get("title", page),
            "desc": meta.get("description", ""),
            "html": html,
            "toc": toc,
        }

    live = [p for p in order if p in pages]

    # ------------------------------------------------- emit
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "style.css"), "w") as f:
        f.write(CSS)

    for i, page in enumerate(live):
        d = pages[page]
        nav = []
        for gname, gpages in groups:
            gp = [p for p in gpages if p in pages]
            if not gp:
                continue
            nav.append(f'<div class="grp">{gname}</div>')
            for p in gp:
                cls = ' class="active"' if p == page else ""
                nav.append(f'<a href="{href_to_file("/" + p)}"{cls}>{pages[p]["title"]}</a>')

        toc = "".join(
            f'<a href="#{sid}" class="lvl{lvl}">{re.sub(chr(60) + "[^>]+>", "", txt)}</a>'
            for lvl, txt, sid in d["toc"]
        )

        prev_p = live[i - 1] if i > 0 else None
        next_p = live[i + 1] if i < len(live) - 1 else None
        pg = []
        if prev_p:
            pg.append(f'<a href="{href_to_file("/" + prev_p)}">'
                      f'<span class="lbl">Previous</span>{pages[prev_p]["title"]}</a>')
        else:
            pg.append("<span></span>")
        if next_p:
            pg.append(f'<a class="nxt" href="{href_to_file("/" + next_p)}">'
                      f'<span class="lbl">Next</span>{pages[next_p]["title"]}</a>')
        pager = f'<div class="pager">{"".join(pg)}</div>'

        lede = f'<p class="lede">{d["desc"]}</p>' if d["desc"] else ""

        out = SHELL.format(
            title=d["title"], desc=d["desc"].replace('"', "&quot;"),
            nav="".join(nav), body=d["html"], toc=toc, pager=pager, lede=lede,
            notice=("The lookup tables are being built. Please do not use them for the time being."
                    if page == "tables" else "This website is being built and is subject to change."),
        )
        with open(os.path.join(OUT, href_to_file("/" + page)), "w") as f:
            f.write(out)

    # search index
    index = []
    for page in live:
        d = pages[page]
        body = re.sub(r"<[^>]+>", " ", d["html"])
        body = re.sub(r"&[a-z]+;|&#\d+;", " ", body)
        body = re.sub(r"\s+", " ", body).strip()
        index.append({
            "u": href_to_file("/" + page),
            "T": d["title"],
            "t": d["title"].lower(),
            "d": d["desc"].lower(),
            "h": " ".join(re.sub(r"<[^>]+>", "", t) for _, t, _ in d["toc"]).lower(),
            "b": body.lower(),
        })
    with open(os.path.join(OUT, "search-index.js"), "w") as f:
        f.write("window.SEARCH_INDEX = " + json.dumps(index, separators=(",", ":")) + ";\n")
    with open(os.path.join(OUT, "search.js"), "w") as f:
        f.write(SEARCH_JS)

    # figures and logos live in the output folder; say so if a page names one that is not there
    for page in live:
        with open(os.path.join(OUT, href_to_file("/" + page))) as f:
            for ref in sorted(set(re.findall(r'(?:src|href)="((?:images|logo|downloads)/[^"]+)"', f.read()))):
                if not os.path.exists(os.path.join(OUT, ref)):
                    print(f"  MISSING {ref}, named in {page}")


    print(f"Built {len(live)} pages into {OUT}")
    for p in live:
        print(f"  {href_to_file('/' + p):32s} {pages[p]['title']}")


if __name__ == "__main__":
    build()
