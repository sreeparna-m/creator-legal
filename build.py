import re, pathlib, html
CSS = "body{font:17px/1.6 -apple-system,Segoe UI,Roboto,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;color:#1d1d1f}h1{font-size:28px}h2{font-size:20px;margin-top:28px}a{color:#0a58ca}footer{margin-top:40px;font-size:14px;color:#666}"
MDNAME = {"privacy": "PRIVACY.md", "terms": "TERMS.md", "data-deletion": "DATA-DELETION.md", "youtube": "YOUTUBE.md"}
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"(?<!\w)_(.+?)_(?!\w)", r"<em>\1</em>", t)
def md2html(md):
    out, lst = [], False
    for line in md.splitlines():
        if line.startswith("- "):
            if not lst: out.append("<ul>"); lst = True
            out.append(f"<li>{inline(line[2:])}</li>"); continue
        if lst: out.append("</ul>"); lst = False
        if line.startswith("## "): out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("# "): out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.strip(): out.append(f"<p>{inline(line)}</p>")
    if lst: out.append("</ul>")
    return "\n".join(out)
def to_md_links(md):
    for k, v in MDNAME.items(): md = md.replace(f"({k}.html)", f"({v})")
    return md
nav = '<footer><a href="index.html">Home</a> · <a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a> · <a href="data-deletion.html">Data deletion</a> · <a href="youtube.html">YouTube app</a></footer>'
for f in pathlib.Path("src").glob("*.md"):
    md = f.read_text(); title = md.splitlines()[0][2:]
    pathlib.Path(f.stem + ".html").write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><style>{CSS}</style></head><body>\n{md2html(md)}\n{nav}</body></html>\n')
    pathlib.Path(MDNAME.get(f.stem, "README.md")).write_text(to_md_links(md))
