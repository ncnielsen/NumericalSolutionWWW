"""Generate the Numerical Solution logo set (run: python3 logo/src/make_logo.py from the repo root).

The full logo keeps the NS monogram of logo/ns-numerical-solution-relativity-logo-transparent.svg
but replaces the static gravity well by a *twisted* one: the radial grid lines are dragged round the
centre by an angle that falls off with radius (frame dragging), which is what the research is about.
Colours are the site's: navy, blue, orange.
"""
import math, os

NAVY9, NAVY8, BLUE6, BLUE3, ORANGE = "#0d1f2d", "#13293d", "#1d5f8a", "#5aa7d6", "#e8832a"
OUT = "img"

CX, CY = 500, 500          # well centre
TILT = 0.38                # ellipse flattening (perspective); 1 = seen from above
DEPTH = 1.0                # 0 = flat (top view)
def depth(r):              # how far a ring sinks into the well (screen y offset)
    return DEPTH * 95 * math.exp(-r / 80)
def twist(r):              # frame dragging angle, decays outwards
    return 3.2 * math.exp(-r / 110)

def P(r, th):
    a = th + twist(r)
    return CX + r * math.cos(a), CY + TILT * r * math.sin(a) + depth(r)

def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

def well(grid, core, rings=(40, 75, 120, 175, 240, 310), spokes=12, w=3.2, nodes=True, fade=True):
    s = []
    rmax = rings[-1]
    for i, r in enumerate(rings):
        op = 0.95 - 0.5 * i / (len(rings) - 1) if fade else 1.0
        s.append(f'<path d="{poly([P(r, 2*math.pi*k/160) for k in range(161)])}Z" '
                 f'fill="none" stroke="{grid}" stroke-width="{w:.1f}" stroke-opacity="{op:.2f}"/>')
    for j in range(spokes):
        th = 2 * math.pi * j / spokes
        r0 = rings[0] if fade else 0.45 * rings[0]   # marks: arms start at the core
        pts = [P(r0 + (rmax - r0) * k / 80, th) for k in range(81)]
        s.append(f'<path d="{poly(pts)}" fill="none" stroke="{grid}" stroke-width="{w*0.8:.1f}" '
                 f'stroke-opacity="{0.55 if fade else 1.0}" stroke-linecap="round"/>')
    if nodes:   # grid points on the ring of sources: the pump
        for j in range(6):
            x, y = P(rings[3], 2 * math.pi * j / 6 + 0.3)
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{core}" fill-opacity="{0.35+0.65*j/5:.2f}"/>')
    x, y = P(0, 0)
    rc = 0.6 * rings[0]
    s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rc:.1f}" ry="{rc*TILT:.1f}" fill="{core}"/>')
    return "\n".join(s)

N_PATH = "M 225 715 L 225 275 L 285 275 L 495 605 L 495 275 L 552 275 L 552 715 L 492 715 L 282 385 L 282 715 Z"
S_PATH = ("M 762 355 C 735 305, 675 275, 608 275 C 520 275, 462 325, 462 392 C 462 465, 522 495, 605 518 "
          "C 682 539, 718 562, 718 612 C 718 662, 672 692, 605 692 C 538 692, 488 662, 462 612 "
          "L 412 645 C 448 708, 518 742, 605 742 C 708 742, 778 688, 778 608 C 778 528, 718 492, 625 466 "
          "C 552 446, 520 426, 520 386 C 520 345, 558 322, 610 322 C 660 322, 695 344, 716 382 Z")

def geodesics(c1, c2, w=1.0):
    return (f'<g fill="none" stroke-linecap="round">'
            f'<path d="M 275 305 C 345 390, 415 545, 505 555 C 595 565, 665 445, 745 485" stroke="{c1}" stroke-width="{7*w}"/>'
            f'<path d="M 290 545 C 340 645, 425 715, 525 735" stroke="{c1}" stroke-width="{6*w}"/>'
            f'<path d="M 730 355 C 655 295, 545 315, 525 395 C 508 465, 615 495, 695 535 C 765 570, 765 665, 685 705" '
            f'stroke="{c2}" stroke-width="{5*w}"/></g>')

def full(dark, glow):
    grid = BLUE3 if dark else BLUE6
    letter_fill = NAVY9 if dark else "#ffffff"
    outline = BLUE3 if dark else NAVY8
    filt = ('<filter id="g" x="-20%" y="-20%" width="140%" height="140%">'
            '<feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/>'
            '<feMergeNode in="SourceGraphic"/></feMerge></filter>') if glow else ""
    # the S lies in front of the N: hide the N wherever the S (with its outline) covers it
    mask = (f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">'
            f'<rect width="1000" height="1000" fill="#fff"/>'
            f'<path d="{S_PATH}" fill="#000" stroke="#000" stroke-width="7"/></mask>')
    f = ' filter="url(#g)"' if glow else ""
    body = (f'<defs>{filt}{mask}</defs>' + well(grid, ORANGE) +
            f'<g{f} stroke-linejoin="round">'
            f'<path d="{N_PATH}" mask="url(#m)" fill="{letter_fill}" fill-opacity="0.45" stroke="{outline}" stroke-width="7"/>'
            f'<path d="{S_PATH}" fill="{letter_fill}" fill-opacity="0.45" stroke="{outline}" stroke-width="7"/></g>'
            f'<g{f}>' + geodesics(ORANGE, grid) + '</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="150 240 700 530" width="700" height="530">{body}</svg>'

def mark(bg, grid, size_class):
    global TILT, DEPTH
    TILT, DEPTH = 1.0, 0.0
    # small mark: the twisted well alone, heavier strokes, fewer lines; cropped square
    if size_class == "tiny":      # 16 px
        w, rings, spokes = 34, (90, 250), 4
    else:                         # 32 px and up
        w, rings, spokes = 30, (75, 170, 265), 6
    tile = f'<rect x="170" y="260" width="660" height="660" rx="120" fill="{bg}"/>' if bg else ""
    tile = tile.replace('x="170" y="260"', 'x="170" y="170"')
    body = tile + well(grid, ORANGE, rings=rings, spokes=spokes, w=w, nodes=False, fade=False)
    TILT, DEPTH = 0.38, 1.0
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="170 170 660 660" width="660" height="660">{body}</svg>'

files = {
    "logo-dark-glow.svg": full(True, True),     # hero (navy background)
    "logo-dark.svg": full(True, False),         # navy background, print
    "logo-light.svg": full(False, False),       # white background
    "mark.svg": mark(None, NAVY8, "small"),     # header on white
    "mark-tile.svg": mark(NAVY9, BLUE3, "small"),    # favicon >= 32 px, any tab colour
    "mark-tile-16.svg": mark(NAVY9, BLUE3, "tiny"),  # favicon 16 px
}
for name, s in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(s + "\n")
print("wrote", ", ".join(files))

def ns_small(bg, letter, grid, tiny=False):
    """The full logo reduced for small sizes: solid letters, one orange geodesic, two twisted rings."""
    global TILT, DEPTH
    TILT, DEPTH = 0.38, 1.0
    rings = (120, 300) if not tiny else (300,)
    w = 14 if not tiny else 22
    back = "".join(
        f'<path d="{poly([P(r, 2*math.pi*k/160) for k in range(161)])}Z" fill="none" stroke="{grid}" stroke-width="{w}"/>'
        for r in rings)
    mask = (f'<defs><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">'
            f'<rect width="1000" height="1000" fill="#fff"/>'
            f'<path d="{S_PATH}" fill="#000" stroke="#000" stroke-width="40" stroke-linejoin="round"/></mask></defs>')
    letters = (f'<path d="{N_PATH}" mask="url(#m)" fill="{letter}"/>'
               f'<path d="{S_PATH}" fill="{letter}"/>')
    geo = (f'<path d="M 275 305 C 345 390, 415 545, 505 555 C 595 565, 665 445, 745 485" fill="none" '
           f'stroke="{ORANGE}" stroke-width="{34 if not tiny else 46}" stroke-linecap="round"/>')
    tile = f'<rect x="150" y="170" width="700" height="700" rx="130" fill="{bg}"/>' if bg else ""
    body = mask + tile + back + letters + geo
    if not bg:   # header: crop to the letters, no tile
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="190 260 620 500" width="620" height="500">{body}</svg>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="150 170 700 700" width="700" height="700">{body}</svg>'

small = {
    "ns-mark.svg": ns_small(None, NAVY8, BLUE3),                 # header on white
    "ns-mark-tile.svg": ns_small(NAVY9, "#e6eff6", BLUE6),       # favicon >= 32 px
    "ns-mark-tile-16.svg": ns_small(NAVY9, "#e6eff6", BLUE6, tiny=True),
}
for name, s in small.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(s + "\n")
print("wrote", ", ".join(small))
