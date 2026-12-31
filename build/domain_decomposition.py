"""Writes the figures and calculated tables of scalability/multi-gpu.html and black-holes-0.004.html (between the gen:dd markers).

Run by hand after changing a number: python3 build/domain_decomposition.py
Numbers: 3 border layers, 22 values of 8 bytes per point; 14.3 ns per point and stage on an RTX 4090 for a refined
box of 193³ points in blocks (measured parts: plan_multi_gpu.md, 4h, in the code repository). Everything else is computed here.
"""
import json
import os
import sys
from math import log10

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = [os.path.join(ROOT, n) for n in ("scalability/multi-gpu.html", "performance/black-holes-0.004.html")]
sys.path.insert(0, os.path.join(ROOT, "..", "tensor", "benchmarks", "tools"))
sys.dont_write_bytecode = True
import domain_decomposition_model as model  # noqa: E402  (the calculation of whole runs lives in the code repository)
BLUE, ORANGE, INK, SOFT, LINE = "#1f6bb0", "#d4691a", "#1b2733", "#4a5866", "#d9e1e8"
H100 = 4.6 / 13.3  # the time of an H100 against an RTX 4090: gpu/devices.json, one kernel on a 149^3 grid
BYTES, NS = 3 * 22 * 8, 14.3  # per n²; per point and stage


def fig(w, h, label, body, caption):
    return (f'<figure style="margin:24px 0">\n<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="display:block;width:100%;height:auto;max-width:{int(w * 1.35)}px" '
            f'font-family="system-ui,sans-serif" font-size="13" fill="{INK}">\n{body}</svg>\n<figcaption class="small" style="margin-top:8px">{caption}</figcaption>\n</figure>\n')


def rect(x, y, w, h, fill="none", stroke="none", extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="{stroke}" {extra}/>\n'


def text(x, y, s, anchor="middle", extra=""):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" {extra}>{s}</text>\n'


def arrow(x1, x2, y, colour):
    d = 6 if x2 > x1 else -6
    return (f'<path d="M{x1:g} {y:g}H{x2 - d:g}" stroke="{colour}" stroke-width="2" fill="none"/>'
            f'<path d="M{x2 - d:g} {y - 5:g}L{x2:g} {y:g}L{x2 - d:g} {y + 5:g}Z" fill="{colour}"/>\n')


def slices():
    """Three slices of space, one above the other in time, each with nested boxes shared by two GPUs."""
    def quad(cx, cy, w, side):
        """Half of a square of width w lying in a slice, seen at an angle; side 0 left, 1 right."""
        h, k = w * .30, w * .16          # depth on the page, and its shift to the right
        x0, x1 = (cx - w / 2, cx) if side == 0 else (cx, cx + w / 2)
        return f"M{x0 - k:.1f} {cy + h / 2:.1f}L{x0 + k:.1f} {cy - h / 2:.1f}L{x1 + k:.1f} {cy - h / 2:.1f}L{x1 - k:.1f} {cy + h / 2:.1f}Z"
    b = ""
    for i, (cy, name) in enumerate(((196, "now"), (122, "next step"), (48, "the step after"))):
        for w, op in ((230, .28), (124, .55), (58, .95)):
            for side, colour in ((0, BLUE), (1, ORANGE)):
                b += f'<path d="{quad(178, cy, w, side)}" fill="#fff"/><path d="{quad(178, cy, w, side)}" fill="{colour}" opacity="{op}" stroke="#fff" stroke-width="1.2"/>\n'
        b += text(334, cy + 4, name, "start")
    b += f'<path d="M22 232V26" stroke="{SOFT}" stroke-width="2"/><path d="M17 28L22 18L27 28Z" fill="{SOFT}"/>' + text(32, 24, "time", "start", f'fill="{SOFT}"')
    b += rect(100, 246, 12, 12, BLUE) + text(118, 257, "GPU 1", "start") + rect(210, 246, 12, 12, ORANGE) + text(228, 257, "GPU 2", "start")
    return fig(420, 266, "Spacetime as a stack of slices of space. Every slice has nested boxes, and every box is shared by two GPUs.", b,
               "Space is cut, time is not. Each slice is computed from the one below it. The darker a box, the finer its points.")


def borders():
    """Two blocks as grid points; hollow points are copies."""
    s, n, b = 14, 9, ""
    for side, colour, other, x0 in ((0, BLUE, ORANGE, 14), (1, ORANGE, BLUE, 216)):
        for i in range(n + 3):
            for j in range(8):
                x, y = x0 + s * i + 7, 44 + s * j
                copy = i >= n if side == 0 else i < 3
                sent = (n - 3 <= i < n) if side == 0 else (3 <= i < 6)
                b += f'<circle cx="{x}" cy="{y}" r="{4.6 if sent or copy else 3.4}" ' + (
                    f'fill="#fff" stroke="{other}" stroke-width="1.6"/>' if copy else f'fill="{colour}" opacity="{1 if sent else .45}"/>')
            b += "\n"
    b += text(14 + s * 4.5, 24, "GPU 1", extra='font-weight="600"') + text(216 + s * 7.5, 24, "GPU 2", extra='font-weight="600"')
    b += arrow(120, 236, 166, BLUE) + arrow(280, 164, 184, ORANGE)
    b += text(200, 206, "each sends its 3 outer layers to the other")
    return fig(400, 216, "Two blocks of grid points, one per GPU. Each GPU sends the three layers of points next to the cut, and keeps a copy of the other GPU's three layers.", b,
               "Blue points belong to GPU 1, orange points to GPU 2. Hollow points are copies: received, never computed. The full-coloured layers are the ones sent.")


def levels():
    """Three nested boxes, each cut into halves."""
    b = ""
    for k, (cx, w) in enumerate(((66, 108), (200, 108), (334, 108))):
        b += rect(cx - w / 2, 34, w / 2 - 1, w, BLUE, extra='opacity=".85"') + rect(cx + 1, 34, w / 2 - 1, w, ORANGE, extra='opacity=".85"')
        m = 6 * 2 ** k if k < 2 else 18
        for i in range(1, m):
            t = w * i / m
            b += f'<path d="M{cx - w / 2:g} {34 + t:g}h{w}M{cx - w / 2 + t:g} 34v{w}" stroke="#fff" stroke-width=".6" opacity=".7"/>\n'
        b += text(cx, 24, ("Coarse level", "Finer level", "Finest level")[k], extra='font-weight="600"')
        if k < 2:
            q = w / 4
            b += rect(cx - q, 34 + q, 2 * q, 2 * q, stroke=INK, extra='stroke-width="2"')
            nx = cx + 134 - w / 2
            b += f'<path d="M{cx + q:g} {34 + q:g}L{nx:g} 34M{cx + q:g} {34 + 3 * q:g}L{nx:g} {34 + w:g}" stroke="{SOFT}" stroke-dasharray="3 3" fill="none"/>\n'
    b += rect(104, 156, 12, 12, BLUE) + text(122, 167, "GPU 1", "start") + rect(214, 156, 12, 12, ORANGE) + text(232, 167, "GPU 2", "start")
    return fig(400, 178, "Three refinement levels, each a finer box inside the last. Every level is cut in two, one half for each GPU.", b,
               "Every level is shared out by itself. If one GPU had the coarse levels and the other the fine ones, they would take turns waiting.")


def stage():
    """One stage on two GPUs: sending first and waiting, against computing while the borders travel."""
    b = ""
    def lane(y, name, parts):
        o = text(6, y + 16, name, "start")
        x = 56
        for w, kind, label in parts:
            style = {"c": (BLUE, "#fff"), "e": ("#8db9e0", INK), "w": ("#eef2f5", SOFT)}[kind]
            o += rect(x, y, w - 2, 24, style[0], extra='rx="3"') + (text(x + w / 2 - 1, y + 16, label, extra=f'fill="{style[1]}" font-size="12"') if label else "")
            x += w
        return o
    b += text(6, 18, "Sending first, then computing", "start", 'font-weight="600"')
    for y, g in ((28, "GPU 1"), (57, "GPU 2")):
        b += lane(y, g, [(120, "w", "wait for borders"), (214, "c", "compute all points")])
    b += text(6, 112, "Computing while the borders travel", "start", 'font-weight="600"')
    for y, g in ((140, "GPU 1"), (187, "GPU 2")):
        b += lane(y, g, [(170, "c", "compute the inside"), (44, "e", "rest")])
    b += rect(56, 168, 118, 15, ORANGE, extra='rx="3"') + text(115, 179.5, "borders travel", extra='fill="#fff" font-size="11.5"')
    b += f'<path d="M270 124V216" stroke="{INK}" stroke-dasharray="4 3"/>' + text(276, 180, "stage done sooner", "start")
    b += arrow(56, 392, 230, SOFT) + text(392, 246, "time", "end", f'fill="{SOFT}"')
    return fig(400, 252, "Timelines of one stage. If the GPUs wait for the borders before computing, the times add up. If they compute the inside of their blocks meanwhile, the sending is hidden.", b,
               "One stage on two GPUs. As long as the borders arrive before the inside is finished, sending them costs almost no time.")


def order():
    """Which level steps when: a finer level takes two half steps per step of its parent."""
    b, x0, w = "", 92, 296
    for k, name in enumerate(("Coarse level", "Finer level", "Finest level")):
        y, m = 34 + 42 * k, 2 ** k
        b += text(4, y + 17, name, "start")
        for i in range(m):
            b += rect(x0 + w * i / m, y, w / m - 3, 24, BLUE, extra=f'rx="3" opacity="{(1, .8, .6)[k]}"')
    for k, seq in enumerate(((1,), (2, 5), (3, 4, 6, 7))):
        for i, v in enumerate(seq):
            b += text(x0 + w * (i + .5) / 2 ** k - 1.5, 51 + 42 * k, str(v), extra=f'fill="{"#fff" if k < 2 else INK}" font-weight="600"')
    b += arrow(x0, 392, 166, SOFT) + text(392, 183, "simulated time", "end", f'fill="{SOFT}"')
    return fig(400, 190, "Order of the steps on three levels: the coarse level first, then the finer level's first half step, then two steps of the finest level, and so on.", b,
               "The numbers give the order for three levels. Only one level is computed at a time, so both GPUs must have a share of each. After its two steps a finer level hands its values back to the coarser one.")


def gain():
    """How many times faster two GPUs are than one, against the box size; all sending hidden."""
    X0, X1, Y0, Y1, N0, N1 = 40, 326, 200, 22, 50, 400
    px, py = lambda n: X0 + (X1 - X0) * (n - N0) / (N1 - N0), lambda v: Y0 - (Y0 - Y1) * v / 2.2
    b = ""
    for v in (0, .5, 1, 1.5, 2):
        b += f'<path d="M{X0} {py(v):.1f}H{X1}" stroke="{SOFT if v == 1 else LINE}" {"stroke-dasharray=\'4 3\'" if v == 1 else ""}/>' + text(X0 - 6, py(v) + 4, f"{v:g}&#215;", "end", f'fill="{SOFT}" font-size="12"')
    for n in (100, 200, 300, 400):
        b += text(px(n), Y0 + 17, f"{n}&#179;", extra=f'fill="{SOFT}" font-size="12"')
    for g, colour, lx, ly in ((10, "#0f3f6e", None, None), (2.5, "#1f6bb0", None, None), (1, "#6aa5d8", None, None)):
        k = NS * 1e-9 * g * 1e9 / 8 / BYTES  # speed-up = k n, at most 2
        top = 2 / k
        pts = [(N0, min(2, k * N0))] + ([(top, 2)] if N0 < top < N1 else []) + [(N1, min(2, k * N1))]
        b += '<path d="M' + "L".join(f"{px(n):.1f} {py(v):.1f}" for n, v in pts) + f'" fill="none" stroke="{colour}" stroke-width="2.5" stroke-linejoin="round"/>\n'
        at = {10: (N0 + 4, 2.07, "start"), 2.5: (190, 1.36, "start"), 1: (262, 0.7, "start")}[g]
        b += text(px(at[0]), py(at[1]), f"{g:g} Gbit/s", at[2], 'font-weight="600"')
    b += text(X1 + 6, py(1) + 4, "one GPU", "start", f'fill="{SOFT}" font-size="12"') + text((X0 + X1) / 2, 236, "points in the box", extra=f'fill="{SOFT}"')
    return fig(400, 244, "Speed-up of two GPUs over one against the size of the box, for networks of 1, 2.5 and 10 gigabits per second. The larger the box, the closer to twice as fast.", b,
               "Calculated: how many times faster two RTX 4090s are than one, at best, for three network speeds. Below the dashed line two GPUs are slower than one.")


def ms(v):
    return f"{v:.0f}" if v >= 9.95 else f"{v:.1f}"


def data_table():
    rows = ""
    for n in (97, 193, 289):
        mb = BYTES * n * n / 1e6
        rows += f"<tr><td>{n}&sup3;</td><td>{n ** 3 / 1e6:.1f} million</td><td>{mb:.0f}&nbsp;MB</td><td>{4 * mb:.0f}&nbsp;MB</td></tr>\n"
    return ('<div class="table-responsive">\n<table class="data">\n<thead><tr><th>Box</th><th>Points</th><th>Each way, per stage</th><th>Each way, per time step</th></tr></thead>\n<tbody>\n'
            + rows + "</tbody>\n</table>\n</div>\n")


def gain_table():
    rows, nets = "", (1, 2.5, 10)
    for n in (97, 193, 289):
        one = n ** 3 * NS / 1e6
        t = [BYTES * n * n * 8 / g / 1e6 for g in nets]
        rows += (f"<tr><td>{n}&sup3;</td><td>{ms(one)}&nbsp;ms</td><td>{ms(one / 2)}&nbsp;ms</td>"
                 + "".join(f"<td>{ms(x)}&nbsp;ms<br><strong>{one / max(one / 2, x):.1f}&times;</strong> ({one / (one / 2 + x):.1f}&times;)</td>" for x in t) + "</tr>\n")
    return ('<div class="table-responsive">\n<table class="data">\n<thead><tr><th>Box</th><th>One GPU, computing</th><th>Two GPUs, computing</th>'
            + "".join(f"<th>Sending at {g:g}&nbsp;Gbit/s</th>" for g in nets) + "</tr></thead>\n<tbody>\n" + rows + "</tbody>\n</table>\n</div>\n")


def wrap_table(head, rows):
    return ('<div class="table-responsive">\n<table class="data">\n<thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead>\n<tbody>\n"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>\n" for r in rows) + "</tbody>\n</table>\n</div>\n")


def crossover_table():
    """The box size from which two equal cards are limited by themselves and not by the connection: n = 2 * 528 / (c B)."""
    nets = (1, 2.5, 10, 25, 100)
    rows = []
    for card in ("RTX 4090", "H100"):
        rows.append([card] + [f"{n:.0f}&sup3;" if (n := 2 * BYTES / ((H100 if card == "H100" else 1) * NS * 1e-9 * g * 1e9 / 8)) > 50 else "below 50&sup3;" for g in nets])
    return wrap_table(["Two of", *(f"{g:g}&nbsp;Gbit/s" for g in nets)], rows)


def hours(h):
    return f"{h:.0f}&nbsp;h" if h >= 9.95 else f"{h:.1f}&nbsp;h"


SETUPS = [("1 x RTX 4090", 120, "1 &times; RTX 4090", "&mdash;"), ("RTX 4090 + RX 9070 XT", 2.5, "RTX 4090 and RX 9070 XT", "2.5&nbsp;Gbit/s"),
          ("2 x RTX 4090", 2.5, "2 &times; RTX 4090", "2.5&nbsp;Gbit/s"), ("2 x RTX 4090", 25, "2 &times; RTX 4090", "25&nbsp;Gbit/s"),
          ("4 x RTX 4090", 120, "4 &times; RTX 4090", "same computer")]
PLANNED = json.load(open(os.path.join(ROOT, "data", "planned_hours.json"), encoding="utf-8"))  # the planner of 0.17.0


def runs_table(run):
    rows = []
    for cards, g, name, link in SETUPS:
        p = next(p for p in PLANNED[run] if p["cards"] == cards and p["gbit_per_s"] == g)
        if p["fits"]:
            cost = p["network_costs_percent"]
            limit = ("<strong>Network</strong>" if cost > 25 else "GPU speed") + (f" (network costs {cost}&nbsp;%)" if cost else "")
            rows.append([name, link, f"<strong>{hours(p['hours'])}</strong>", limit])
        else:
            rows.append([name, link, "does not fit", "<strong>GPU memory</strong>"])
    rows.append(["1 &times; H100", "&mdash;", f"<strong>{hours(PLANNED['h100_hours'][run])}</strong>", "GPU speed"])
    return wrap_table(["GPUs", "Connection", "Whole run", "Limited by"], rows)


def run_small():
    return runs_table("small")


def run_large():
    return runs_table("large")


def network():
    """Hours of the larger run against the speed of the connection, for two RTX 4090s."""
    X0, X1, Y0, Y1 = 44, 330, 206, 30
    lo, hi = log10(2), log10(50)
    px, py = lambda g: X0 + (X1 - X0) * log10(g) / 2, lambda h: Y0 - (Y0 - Y1) * (log10(h) - lo) / (hi - lo)
    b = ""
    for h in (2, 5, 10, 20, 50):
        b += f'<path d="M{X0} {py(h):.1f}H{X1}" stroke="{LINE}"/>' + text(X0 - 6, py(h) + 4, f"{h} h", "end", f'fill="{SOFT}" font-size="12"')
    for g in (1, 2.5, 10, 25, 100):
        b += text(px(g), Y0 + 17, f"{g:g}", extra=f'fill="{SOFT}" font-size="12"')
    pts = [(p["gbit_per_s"], p["hours"]) for p in PLANNED["large"] if p["cards"] == "2 x RTX 4090" and p["where"] == "network"]
    pts.append((100, pts[-1][1]))  # from 10 Gbit/s on the network no longer matters, also in one computer (120)
    b += '<path d="M' + "L".join(f"{px(g):.1f} {py(h):.1f}" for g, h in pts) + f'" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-linejoin="round"/>\n'
    b += "".join(f'<circle cx="{px(g):.1f}" cy="{py(h):.1f}" r="4" fill="{BLUE}"/>' for g, h in pts[:-1]) + "\n"
    b += text(X1 + 5, py(pts[-1][1]) + 4, "2 &#215; 4090", "start", 'font-weight="600"')
    b += text((X0 + X1) / 2, Y0 + 36, "speed of the connection, Gbit/s", extra=f'fill="{SOFT}"')
    b += text(px(1.15), 20, "network limits", "start", f'fill="{SOFT}"') + text(px(100), 20, "GPUs limit", "end", f'fill="{SOFT}"')
    b += arrow(px(1.15) + 92, px(100) - 70, 16, SOFT)
    return fig(400, 250, "Calculated time of the larger run against the speed of the connection. The time falls until the network is fast enough, then stays the same.", b,
               "Calculated time of the larger run on two RTX 4090s, at the marked speeds. Where the line is flat, a faster network no longer helps.")


def phases_table():
    """The phases of the larger run, with the shortest measurement (the planner of 0.13.0, whose phases the code repository stores)."""
    b, c, g, rows = model.B, ["RTX 4090"] * 2, 2.5, []
    for k, p in enumerate(b.phases()):
        if p > 0:
            rows.append([f"{k} of 5" if k else "none", f"{model.points(b.boxes(k)) / 1e6:.0f} million", f"{p:g}&nbsp;M", f"{model.seconds_per_m(b, k, c, g):.0f}&nbsp;s"])
    rows.append(["<strong>Whole run</strong>", "", "<strong>250&nbsp;M</strong>", f"<strong>{hours(model.whole_run(b, c, g)[0])}</strong>"])
    rows.append(["<strong>Shortest measurement</strong>", "", f"{3 * .25 * b.h0:g}&nbsp;M each", f"<strong>{60 * model.short_run(b, c, g):.0f}&nbsp;min</strong>"])
    return wrap_table(["Levels merged", "Points", "Lasts", "2 &times; RTX 4090, 2.5&nbsp;Gbit/s: per M"], rows)


if __name__ == "__main__":
    pages = {p: open(p, encoding="utf-8").read() for p in PAGES}
    for f in (slices, borders, levels, stage, order, gain, data_table, gain_table, crossover_table, network, run_small, run_large, phases_table):
        a, z = f"<!-- dd:{f.__name__} -->\n", f"<!-- /dd:{f.__name__} -->"
        at = [p for p in PAGES if a in pages[p]]
        assert len(at) == 1 and pages[at[0]].count(a) == 1 and pages[at[0]].count(z) == 1, f.__name__
        page = pages[at[0]]
        pages[at[0]] = page[:page.index(a) + len(a)] + f() + page[page.index(z):]
    for p, page in pages.items():
        open(p, "w", encoding="utf-8").write(page)
