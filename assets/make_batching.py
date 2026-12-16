"""Draws batching_{light,dark}.svg: the same 12 requests under two schedulers.

The picture is a small simulation, not a measurement. Run: python3 assets/make_batching.py
"""
import heapq
from pathlib import Path

LENGTHS = [8, 2, 3, 1, 2, 7, 1, 3, 3, 2, 6, 2]  # tokens each request generates
SLOTS = 4


def static(lengths):
    """Run requests in groups of four; a group ends when its longest request ends."""
    out, start = [], 0
    for i in range(0, len(lengths), SLOTS):
        group = lengths[i:i + SLOTS]
        out += [(slot, start, n, i + slot + 1) for slot, n in enumerate(group)]
        start += max(group)
    return out, start


def continuous(lengths):
    """Give each free slot to the next waiting request straight away."""
    free = [(0, s) for s in range(SLOTS)]
    heapq.heapify(free)
    out = []
    for i, n in enumerate(lengths):
        t, slot = heapq.heappop(free)
        out.append((slot, t, n, i + 1))
        heapq.heappush(free, (t + n, slot))
    return out, max(t for t, _ in free)


THEMES = {
    "light": dict(ink="#1f2328", soft="#59636e", a="#2a78d6", track="#eaeef2", line="#d1242f"),
    "dark": dict(ink="#f0f6fc", soft="#9198a1", a="#3987e5", track="#21262d", line="#ff7b72"),
}


def draw(theme):
    c = THEMES[theme]
    unit, row, gap, x0 = 36, 24, 4, 12
    end = static(LENGTHS)[1]
    width, height = x0 * 2 + end * unit, 348
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        'role="img" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">',
        f'<title>Twelve requests on one GPU with four slots. Static batching takes {end} steps, '
        f'continuous batching takes {continuous(LENGTHS)[1]}.</title>',
        '<style>.sweep{animation:sweep 12s linear infinite}.head{animation:head 12s linear infinite}'
        f'@keyframes sweep{{0%{{transform:scaleX(0)}}70%,100%{{transform:scaleX(1)}}}}'
        f'@keyframes head{{0%{{transform:translateX(0);opacity:1}}70%{{transform:translateX({end*unit}px);opacity:1}}'
        f'72%,100%{{transform:translateX({end*unit}px);opacity:0}}}}'
        '@media (prefers-reduced-motion:reduce){.sweep,.head{animation:none}.head{opacity:0}}</style>',
        f'<clipPath id="c"><rect class="sweep" style="transform-origin:{x0}px 0" x="{x0}" y="0" '
        f'width="{end*unit}" height="{height}"/></clipPath>',
    ]
    y = 0
    for name, note, (jobs, total) in (
        ("Static batching", "everyone waits for the slowest request", static(LENGTHS)),
        ("Continuous batching", "a free slot takes the next request", continuous(LENGTHS)),
    ):
        s.append(f'<text x="{x0}" y="{y+24}" font-size="19" font-weight="600" fill="{c["ink"]}">{name}'
                 f'<tspan font-weight="400" fill="{c["soft"]}" dx="10">{note}</tspan></text>')
        top = y + 40
        for r in range(SLOTS):
            s.append(f'<rect x="{x0}" y="{top+r*(row+gap)}" width="{total*unit-2}" height="{row}" rx="4" fill="{c["track"]}"/>')
        s.append('<g clip-path="url(#c)">')
        for slot, t, n, rid in jobs:
            x, yy = x0 + t * unit, top + slot * (row + gap)
            s.append(f'<rect x="{x}" y="{yy}" width="{n*unit-2}" height="{row}" rx="4" fill="{c["a"]}"/>'
                     f'<text x="{x+(n*unit-2)/2}" y="{yy+17}" font-size="14" font-weight="600" text-anchor="middle" fill="#fff">{rid}</text>')
        s.append('</g>')
        if total < end:
            s.append(f'<text x="{x0+total*unit+12}" y="{top+62}" font-size="19" font-weight="600" fill="{c["ink"]}">'
                     f'done in {total} steps, not {end}</text>')
        y += 176
    s.append(f'<g class="head" fill="{c["line"]}"><rect x="{x0-1}" y="36" width="2" height="116"/>'
             f'<rect x="{x0-1}" y="212" width="2" height="116"/></g></svg>')
    return "\n".join(s) + "\n"


if __name__ == "__main__":
    here = Path(__file__).parent
    for theme in THEMES:
        (here / f"batching_{theme}.svg").write_text(draw(theme))
    print("static", static(LENGTHS)[1], "continuous", continuous(LENGTHS)[1])
