"""The GitHub cover and interactive book spines share a single SVG layout."""

from html import escape
from urllib.parse import quote


# Width, height, cloth and type.  One shelf stays legible even in a long catalogue.
STYLES = (
    (45, 188, "184e44", "fff3cf"), (37, 171, "ab3d22", "fff3cf"),
    (50, 220, "e5d4ad", "2d2b23"), (42, 222, "303e4f", "fff3cf"),
    (45, 193, "e0aa55", "2d2b23"), (42, 203, "8a2d23", "fff3cf"),
    (38, 186, "c8c8ac", "2d2b23"), (34, 174, "1e4b4b", "fff3cf"),
    (49, 205, "303c46", "fff3cf"), (41, 188, "ae4c2d", "fff3cf"),
    (39, 195, "c1b497", "2d2b23"), (44, 213, "426455", "fff3cf"),
    (50, 232, "213d50", "fff3cf"), (41, 201, "8c3732", "fff3cf"),
)
LIMIT = len(STYLES)
SERIF = "Songti SC, Noto Serif CJK SC, Source Han Serif SC, SimSun, serif"


def binding(position):
    """Keep each book's cloth and ink in sync across the shelf and directory."""
    return STYLES[position % LIMIT][2:]


def vertical(text, y, size, step):
    # Explicit positions also work in viewers without SVG writing-mode support.
    return "".join(
        f'<text y="{y + i * step:.1f}" font-size="{size:.1f}">{escape(ch)}</text>'
        for i, ch in enumerate(text)
    )


def spines(books, start, base=""):
    """Draw up to LIMIT spines. Only the offline HTML needs interactive links."""
    shade = f"cloth-{start}"
    art = [f'''<defs><linearGradient id="{shade}">
<stop stop-color="#000" stop-opacity=".18"/>
<stop offset=".14" stop-color="#000" stop-opacity="0"/>
<stop offset=".5" stop-color="#fff" stop-opacity=".075"/>
<stop offset=".85" stop-color="#000" stop-opacity="0"/>
<stop offset="1" stop-color="#000" stop-opacity=".2"/>
</linearGradient></defs>''']
    x = 0
    for i, book in enumerate(books):
        w, h = STYLES[i][:2]
        cloth, ink = binding(start + i)
        lean = i == LIMIT - 1
        if lean:
            x += 44
        label = f'《{book.title}》{book.note} · {book.count} 张能力卡'
        if base:
            url = escape(base + quote(book.skill))
            art.append(f'<a href="{url}" target="_blank" rel="noopener" aria-label="{escape(label)}">')
        title = book.title if len(book.title) <= 12 else book.title[:11] + "…"
        step = min(19, (h - 55 - 13 * len(book.note)) / len(title))
        center = w / 2
        num = start + i + 1
        art.append(f'''<g transform="translate({x+center} {238 if lean else 242}) rotate({-12 if lean else 0})">
<g class="spine" text-anchor="middle" font-family="{SERIF}" fill="#{ink}" font-weight="bold" text-rendering="geometricPrecision">
<title>{escape(label)}</title>
<rect x="{-center}" y="{-h}" width="{w}" height="{h}" rx="2" fill="#{cloth}"/>
<rect x="{-center}" y="{-h}" width="{w}" height="{h}" rx="2" fill="url(#{shade})"/>
<path d="M{-center} {-h+7}h{w} M{-center} -9h{w}" stroke="#{ink}" opacity=".75"/>
{vertical(title, -h+28, min(17, step*.92), step)}
{vertical(book.note, -41-13*(len(book.note)-1), 11, 13)}
<text y="-18" font-family="Georgia,serif" font-size="11">{num:02d}</text>''')
        if i % 4 == 0 and num < 100:
            art.append(f'<circle cy="-22" r="10" stroke="#{ink}" fill="none"/>')
        art.append("</g></g>" + ("</a>" if base else ""))
        x += w + (6 if i == 6 else 1)
    return "\n".join(art)


def cover(books, total, owner):
    start = max(0, len(books) - LIMIT)
    count = f"{len(books)} 本书　·　{total} 张能力卡"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1140 350" width="1140" height="350">
<title>书架 · {count}</title>
<rect width="1140" height="350" fill="#f8f5ec"/>
<g fill="#262722" font-family="{SERIF}">
<path d="M60 41h18v24l-9-6-9 6z" fill="#ac3820"/>
<text x="91" y="59" font-family="monospace" font-size="14" font-weight="bold" letter-spacing="2.8">SHUJIA-SKILL</text>
<text x="1080" y="59" font-size="15" text-anchor="end">{escape(owner)}　/　{count}</text>
<path d="M60 79h1020" stroke="#262722"/>
<text x="60" y="234" font-size="106" letter-spacing="12" font-weight="bold">书架</text>
<text x="60" y="292" font-size="21" letter-spacing="1" fill="#ac3820">带个问题来，借个办法走。</text>
<g transform="translate(419 103)">{spines(books[start:], start)}</g>
<path d="M60 348h1020" stroke="#262722" stroke-width="4"/>
</g>
</svg>
'''


def narrow_cover(books, total, owner):
    """Stack the masthead above the books on phones so the spines stay legible."""
    start = max(0, len(books) - LIMIT)
    count = f"{len(books)} 本书　·　{total} 张能力卡"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 450" width="720" height="450">
<title>书架 · {count}</title>
<rect width="720" height="450" fill="#f8f5ec"/>
<g fill="#262722" font-family="{SERIF}">
<path d="M28 26h20v28l-10-7-10 7z" fill="#ac3820"/>
<text x="64" y="48" font-family="monospace" font-size="21" font-weight="bold" letter-spacing="2">SHUJIA-SKILL</text>
<text x="692" y="48" font-size="21" text-anchor="end">{escape(owner)}　/　{count}</text>
<path d="M28 72h664" stroke="#262722"/>
<text x="28" y="166" font-size="84" letter-spacing="7" font-weight="bold">书架</text>
<text x="698" y="151" text-anchor="end" font-size="29" letter-spacing="1" fill="#ac3820">带个问题来，借个办法走。</text>
<g transform="translate(28 204)">{spines(books[start:], start)}</g>
<path d="M28 448h664" stroke="#262722" stroke-width="4"/>
</g>
</svg>
'''


def interactive(books, base):
    """Open on the latest titles. Keep older shelves reachable by button."""
    pages = []
    for end in range(len(books), 0, -LIMIT):
        start = max(0, end - LIMIT)
        pages.append(f'<div class="row" {"" if not pages else "hidden"}>'
                     f'<svg viewBox="0 0 665 242" aria-label="书目 {start+1} 至 {end}">'
                     f'{spines(books[start:end], start, base)}</svg></div>')
    if len(pages) > 1:
        pages.append(f'<button type="button" class="next">换一层 · 1 / {len(pages)}</button>')
    return "".join(pages)
