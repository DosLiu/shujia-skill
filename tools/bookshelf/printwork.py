"""Typeset the GitHub edition. The standalone reader keeps the plain Markdown."""

import re
from html import escape

from bs4 import BeautifulSoup

from cover import LIMIT, SERIF, binding


PAPER = "#f8f5ec"
INK = "#262722"
RED = "#ac3820"
GREEN = "#1d5950"
NUMERAL = "Georgia, Times New Roman, serif"
CLOTH = (RED, GREEN, "#ac551e", "#28465a")
FOLDER = "assets/readme/"


def svg(width, height, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
<title>{escape(title)}</title>
{body}
</svg>
'''


def tab(i, count, label, narrow=False):
    """Four independent links on the same sheet as the cover."""
    if narrow:
        border = '<path d="M1 20v52" stroke="#d8d1be" stroke-width="2"/>' if i > 1 else ""
        return svg(180, 100, label, f'''<rect width="180" height="100" fill="{PAPER}"/>
{border}
<text x="90" y="33" fill="{RED}" font-size="25" font-family="{NUMERAL}" text-anchor="middle" font-style="italic">{i:02d}</text>
<text x="90" y="70" fill="{GREEN}" font-size="29" font-family="{SERIF}" font-weight="bold" text-anchor="middle" text-rendering="geometricPrecision">{escape(label)}</text>
<path d="M{28 if i==1 else 0} 89H{152 if i==count else 180}" stroke="{INK}" stroke-width="1.5"/>''')
    left = 60 if i == 1 else 0
    right = 225 if i == count else 285
    x = (left + right) / 2
    border = '<path d="M.5 22v26" stroke="#c8c3b5"/>' if i > 1 else ""
    return svg(285, 84, label, f'''<rect width="285" height="84" fill="{PAPER}"/>
{border}
<text x="{x-64}" y="43" fill="{RED}" font-family="{NUMERAL}" font-size="24" text-anchor="middle" font-style="italic">{i:02d}</text>
<text x="{x+20}" y="44" text-anchor="middle" fill="{GREEN}" font-family="{SERIF}" font-size="23" letter-spacing="2" font-weight="bold" text-rendering="geometricPrecision">{escape(label)}</text>
<path d="M{left} 69H{right}" stroke="{INK}" stroke-width="1.25"/>''')


def ribbon(i):
    color = CLOTH[(i - 1) % len(CLOTH)]
    return svg(46, 36, f"{i:02d}", f'''<path d="M0 0h34v36l-17-7-17 7Z" fill="{color}"/>
<path d="M3.5 0v30l13.5-5.4L30.5 30V0" fill="none" stroke="#ffedc4" stroke-width=".7" opacity=".65"/>
<text x="17" y="19" fill="#fff4d8" font-family="{NUMERAL}" font-size="18" font-style="italic" text-anchor="middle">{i:02d}</text>''')


def book_icon(position):
    name = f"{FOLDER}cloth-{position % LIMIT + 1:02d}.svg"
    return f'<img src="{name}" width="25" align="middle" alt="">'


def book_cover(position):
    cloth, ink = binding(position)
    return svg(30, 28, "书目", f'''<path d="M4 1h16v26H4q-4 0-4-4V5q0-4 4-4Z" fill="#{cloth}"/>
<path d="M4 1v21" stroke="#000" opacity=".22"/>
<path d="M7 7h10m-10 2h10M7 17h10" stroke="#{ink}"/>
<path d="M4 22h15v3.5H4q-3.5-1.75 0-3.5Z" fill="#fff3d0" stroke="#5a4d38" stroke-width=".4"/>''')


def endpiece():
    return svg(840, 56, "书末", f'''<path d="M0 28h368m104 0h368" stroke="#b8a685"/>
<path d="M372 28l4-3 4 3-4 3zM460 28l4-3 4 3-4 3z" fill="#b8a685"/>
<g stroke="{GREEN}" stroke-width="2" stroke-linejoin="round">
<path d="M420 44q-12-6-28-3V13q15-4 28 4 13-8 28-4v28q-16-3-28 3Z" fill="{GREEN}"/>
<path d="M420 42q-10-8-24-5V9q15-2 24 6 9-8 24-6v28q-14-3-24 5ZM420 15v26" fill="{PAPER}"/>
</g>
<path d="M430 9l7-1v18l-3.5-3-3.5 4Z" fill="{RED}"/>''')


def ticket(message, narrow=False):
    """A stationery slip carrying the one-line message from the bookshop."""
    w, h = (650, 134) if narrow else (960, 126)
    x = 147 if narrow else 204
    size = min(31 if narrow else 29, (w - x - (12 if narrow else 188)) / len(message))
    stamp = "" if narrow else f'''<g transform="translate(850 63) rotate(10)" fill="{RED}" font-family="{SERIF}">
<g fill="none" stroke="{RED}"><circle r="47" stroke-width="2.5"/><circle r="43"/>
<path d="M-37-14h74m-74 29h74" stroke-width="1.5"/>
<path d="M-5-28H5M0-33v10M-4-32l8 8M-4-24l8-8M-5 29H5M0 24v10M-4 25l8 8M-4 33l8-8"/></g>
<text y="8" font-size="21" text-anchor="middle" font-weight="bold" letter-spacing="2">待回复</text></g>'''
    return svg(w, h, message, f'''<rect width="{w}" height="{h}" fill="{PAPER}"/>
<path d="M0 0h6v{h}H0Z" fill="{RED}"/>
<path d="M{x-25} 0v{h}" stroke="#c4b698" stroke-width="1.5" stroke-dasharray="4 4"/>
<g transform="translate({16 if narrow else 40} {8 if narrow else 4})">
<path d="M4 100q44-16 98-9L61 113Z" fill="#e7decb"/>
<g fill="none" stroke="#513a28" stroke-linecap="round" stroke-linejoin="round">
<path d="M46 11l9 45 32 43M76 55L57 89" stroke-width="5"/>
<path d="M46 11l9 45 32 43M76 55L57 89" stroke="#cb985b" stroke-width="2"/>
<path d="M15 16l11 47 29 46M54 67L23 96M29 86l29-8M48 99l34-10" stroke-width="6"/>
<path d="M15 16l11 47 29 46M54 67L23 96M29 86l29-8M48 99l34-10" stroke="#e1b878" stroke-width="3"/>
<path d="M17 32l-4-17Q25 7 47 10l3 17Q35 23 17 32Z" fill="#aa7135" stroke-width="2"/>
<path d="M15 16Q27 9 47 11l3 13Q32 22 18 30Z" fill="#dfb87b"/>
<path d="M21 19q12-6 23-4M28 21l10-2M21 26l3-2" stroke="#99622b"/>
<path d="M22 57l33-8 30 9v5L53 74l-31-11Z" fill="#a56934" stroke-width="2"/>
<path d="M22 57l33-8 30 9-32 11Z" fill="#edc783" stroke-width="1.6"/>
<path d="M30 60l33-9M38 63l32-10M46 66l32-11" stroke="#ae7542"/>
<circle cx="37" cy="81" r="2" fill="#ffeaad"/>
<circle cx="18" cy="21" r="1.3"/><circle cx="45" cy="16" r="1.3"/>
</g>
<g stroke="#123f35" stroke-linejoin="round" stroke-width="1.5">
<path d="M34 51l23-6 16 5v6l-24 7-15-6Z" fill="#fff1d4"/>
<path d="M34 51l23-6 16 5-24 7-15-6v6l15 6v-6" fill="#306354"/>
<path d="M73 56l-24 7" fill="none"/>
</g>
<path d="M61 56v9l3-3 3 1v-9Z" fill="{RED}"/>
</g>
<g font-family="{SERIF}" text-rendering="geometricPrecision">
<text x="{x+2}" y="{44 if narrow else 42}" font-size="{21 if narrow else 16}" letter-spacing="3" fill="{GREEN}">周六读书会　/　采购单</text>
<text x="{x}" y="{96 if narrow else 90}" font-size="{size:.2f}" fill="#8d321f" font-weight="bold">{escape(message)}</text>
</g>
{stamp}''')


def picture(name, alt, width="100%"):
    return (f'<picture><source media="(max-width: 600px)" srcset="{FOLDER}{name}-small.svg">'
            f'<img src="{FOLDER}{name}.svg" alt="{escape(alt)}" width="{width}" align="middle"></picture>')


def edition(source):
    """Add decorations after the source links have been checked by preview()."""
    head, content = source.split("</p>", 1)
    comment, cover, navigation = head.split("\n\n", 2)
    title, path = re.fullmatch(r"# !\[(.+)\]\((.+)\)", cover).groups()
    links = BeautifulSoup(navigation, "html.parser").select("a")
    files = {f"{FOLDER}cloth-{i+1:02d}.svg": book_cover(i) for i in range(LIMIT)}
    header = [
        '<p align="center">',
        '<picture><source media="(max-width: 600px)" srcset="' + FOLDER + 'mobile.svg">',
        f'<img src="{path}" alt="{escape(title)}" width="100%" align="middle"></picture><br>',
    ]
    for i, link in enumerate(links, 1):
        label = link.get_text()
        name = f"tab-{i:02d}"
        files[FOLDER + name + ".svg"] = tab(i, len(links), label)
        files[FOLDER + name + "-small.svg"] = tab(i, len(links), label, narrow=True)
        image = picture(name, label, f"{100/len(links):g}%")
        header.append(f'<a href="{escape(link["href"])}">{image}</a>')
    header.append("</p>")
    if len(re.findall(r"^## .+", content, re.M)) != len(links):
        raise ValueError("请为每个章节保留一个导航入口")
    headings = iter(range(1, len(links) + 1))

    def chapter(match):
        i = next(headings)
        name = f"{FOLDER}chapter-{i:02d}.svg"
        files[name] = ribbon(i)
        return f'## <img src="{name}" width="46" alt="" align="middle">{match[1]}'

    content = re.sub(r"^## (.+)$", chapter, content, flags=re.M)
    order = re.search(r"^> \*\*(.+)\*\*$", content, re.M)
    if order:
        files[FOLDER + "order.svg"] = ticket(order[1])
        files[FOLDER + "order-small.svg"] = ticket(order[1], narrow=True)
        content = content.replace(order[0], picture("order", order[1]), 1)
    files[FOLDER + "end.svg"] = endpiece()
    content = content.replace("\n---\n", f'\n<img src="{FOLDER}end.svg" width="100%" alt="">\n', 1)
    files["README.md"] = comment + "\n\n" + "".join(header) + content
    return files
