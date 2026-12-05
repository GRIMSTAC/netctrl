"""True-vector GRIMSTAC mark rebuilt from the site's traced outline (site/hero3d/logo-outline.json) + the 8 module squares."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUTLINE = json.load(open(os.path.join(HERE, "site/hero3d/logo-outline.json")))
CX, CY = 567.5, 465.5                      # outline origin in logo pixel space (from site/hero3d/scene.js)
GOLD = "#BF9159"                           # sampled from the official PNG
MODS = [(368,82,"d"),(767,82,"d"),(966,279,"l"),(966,653,"l"),(767,851,"u"),(368,851,"u"),(169,653,"r"),(169,279,"r")]  # centre, direction the stub runs
HALF, STUB_W, STUB_END = 75, 50, 123
VIEWBOX = (84, -3, 967, 939)

def path(poly): return "M" + "L".join(f"{x+CX:.1f} {y+CY:.1f}" for x, y in poly) + "Z"

def mark_svg_inner(ink="#161311", gold=GOLD):
    knot = path(OUTLINE[1]) + path(OUTLINE[3])          # big outline minus centre aperture (evenodd)
    out = f'<path d="{knot}" fill="{ink}" fill-rule="evenodd"/>'
    out += "".join(f'<path d="{path(OUTLINE[i])}" fill="{ink}"/>' for i in (0, 2, 4, 5))
    for x, y, d in MODS:
        sx, sy = {"d": (x - STUB_W/2, y + HALF), "u": (x - STUB_W/2, y - STUB_END), "l": (x - STUB_END, y - STUB_W/2), "r": (x + HALF, y - STUB_W/2)}[d]
        w, h = (STUB_W, STUB_END - HALF) if d in "du" else (STUB_END - HALF, STUB_W)
        out += f'<rect x="{sx}" y="{sy}" width="{w}" height="{h}" fill="{ink}"/>'
        out += f'<rect x="{x-HALF}" y="{y-HALF}" width="{2*HALF}" height="{2*HALF}" fill="{gold}"/>'
    return out

def mark_svg(ink="#161311", gold=GOLD, bg=None, size=None):
    x, y, w, h = VIEWBOX
    bgr = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    sz = f' width="{size}" height="{int(size*h/w)}"' if size else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"{sz}>{bgr}{mark_svg_inner(ink, gold)}</svg>\n'

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    open("out/vector-mark-light.svg", "w").write(mark_svg())
    open("out/vector-mark-dark.svg", "w").write(mark_svg(ink="#F7EFE2"))
