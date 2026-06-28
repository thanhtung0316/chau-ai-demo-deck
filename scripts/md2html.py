#!/usr/bin/env python3
"""Lightweight markdown -> standalone HTML (headings, tables, lists, blockquote, bold, code, hr)."""
import re, html, sys

src, dst, title = sys.argv[1], sys.argv[2], sys.argv[3]
lines = open(src, encoding="utf-8").read().split("\n")

def inline(t):
    t = html.escape(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    return t

out, i, n = [], 0, len(lines)
def close_list(stack):
    while stack:
        out.append("</ul>"); stack.pop()

list_open = False
while i < n:
    ln = lines[i]
    s = ln.strip()
    # table block
    if s.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|?$", lines[i+1].strip()):
        if list_open: out.append("</ul>"); list_open=False
        header = [c.strip() for c in s.strip("|").split("|")]
        out.append('<table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in header) + "</tr></thead><tbody>")
        i += 2
        while i < n and lines[i].strip().startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>")
            i += 1
        out.append("</tbody></table>")
        continue
    if not s:
        if list_open: out.append("</ul>"); list_open=False
        i += 1; continue
    if s.startswith("### "):
        if list_open: out.append("</ul>"); list_open=False
        out.append(f"<h3>{inline(s[4:])}</h3>")
    elif s.startswith("## "):
        if list_open: out.append("</ul>"); list_open=False
        out.append(f"<h2>{inline(s[3:])}</h2>")
    elif s.startswith("# "):
        if list_open: out.append("</ul>"); list_open=False
        out.append(f"<h1>{inline(s[2:])}</h1>")
    elif s == "---":
        if list_open: out.append("</ul>"); list_open=False
        out.append("<hr>")
    elif s.startswith("> "):
        if list_open: out.append("</ul>"); list_open=False
        out.append(f"<blockquote>{inline(s[2:])}</blockquote>")
    elif s.startswith("- ") or re.match(r"^\d+\.\s", s):
        if not list_open: out.append("<ul>"); list_open=True
        item = s[2:] if s.startswith("- ") else re.sub(r"^\d+\.\s", "", s)
        out.append(f"<li>{inline(item)}</li>")
    else:
        if list_open: out.append("</ul>"); list_open=False
        out.append(f"<p>{inline(s)}</p>")
    i += 1
if list_open: out.append("</ul>")

body = "\n".join(out)
css = """
body{font-family:-apple-system,'Hiragino Kaku Gothic ProN','Noto Sans JP','Segoe UI',sans-serif;max-width:880px;margin:0 auto;padding:40px 24px;color:#1c1c1e;line-height:1.65;background:#fff}
h1{font-size:1.9rem;border-bottom:3px solid #e6007e;padding-bottom:.3em}
h2{font-size:1.35rem;margin-top:2em;color:#c0006a;border-bottom:1px solid #eee;padding-bottom:.2em}
h3{font-size:1.08rem;margin-top:1.4em;color:#333}
table{border-collapse:collapse;width:100%;margin:1em 0;font-size:.92rem}
th,td{border:1px solid #e3e3e3;padding:8px 10px;text-align:left;vertical-align:top}
th{background:#fbe9f2}
blockquote{border-left:4px solid #e6007e;background:#fdf4f9;margin:.6em 0;padding:.5em 1em;border-radius:0 6px 6px 0}
code{background:#f1f1f4;padding:2px 6px;border-radius:4px;font-size:.88em;font-family:'SF Mono',Menlo,monospace}
ul{padding-left:1.4em}li{margin:.25em 0}
hr{border:none;border-top:1px solid #eaeaea;margin:2em 0}
strong{color:#111}
"""
open(dst, "w", encoding="utf-8").write(
    f"<!doctype html><html lang='vi'><head><meta charset='utf-8'>"
    f"<meta name='viewport' content='width=device-width,initial-scale=1'>"
    f"<title>{html.escape(title)}</title><style>{css}</style></head><body>{body}</body></html>"
)
print("wrote", dst)
