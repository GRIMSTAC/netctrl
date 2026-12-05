"""GRIMSTAC vector art: page glyphs and editorial scenes.

Everything is drawn here as inline SVG in the site palette so that artwork stays
crisp, consistent and free of generated-image artefacts. Scenes share one set of
primitives (cards, racks, documents, connectors) and a 600x400 frame.
"""
from html import escape

INK = '#231f1b'
INK_SOFT = '#6a5f55'
PAPER = '#fbf7f0'
PLATE = '#ece3d4'
LINE = '#d3c4ad'
SAGE = '#8b9a7c'
SAGE_LIGHT = '#d4dbc8'
SAGE_DEEP = '#4f5d47'
COPPER = '#b4683c'
COPPER_LIGHT = '#e7bf9e'
FONT = "'Source Sans 3',system-ui,sans-serif"

# 24-unit line icons. Copper accents use class "a" (fill) or "as" (stroke).
ICONS = {
 'compass': '<circle cx="12" cy="12" r="9"/><path class="a" d="M12 6.2 14.3 12H9.7z"/><path d="M9.7 12 12 17.8 14.3 12"/>',
 'nodes': '<circle cx="6" cy="7" r="2.4"/><circle cx="18" cy="7" r="2.4"/><circle class="a" cx="12" cy="18" r="2.6"/><path d="M8.4 7h7.2M7.2 9.1l3.6 6.6M16.8 9.1l-3.6 6.6"/>',
 'agent': '<circle cx="10" cy="8.5" r="3.2"/><path d="M4 19.5c0-3.6 2.7-6 6-6s6 2.4 6 6"/><path class="a" d="M18.5 3.2c.3 1.9 1.1 2.7 3 3-1.9.3-2.7 1.1-3 3-.3-1.9-1.1-2.7-3-3 1.9-.3 2.7-1.1 3-3z"/>',
 'server': '<rect x="3.5" y="4" width="13" height="6" rx="1.5"/><rect x="3.5" y="12" width="13" height="6" rx="1.5"/><circle cx="6.6" cy="7" r=".7" class="a"/><circle cx="6.6" cy="15" r=".7" class="a"/><rect class="a" x="15.5" y="14.8" width="6" height="5.2" rx="1"/><path d="M16.9 14.8v-1.5a1.6 1.6 0 0 1 3.2 0v1.5"/>',
 'cycle': '<path d="M19 12a7 7 0 0 1-12.2 4.7M6.3 19.7l.5-3 2.9.6M5 12a7 7 0 0 1 12.2-4.7M17.7 4.3l-.5 3-2.9-.6"/><circle class="a" cx="12" cy="12" r="2.2"/>',
 'code': '<path d="M8.5 7 3.5 12l5 5M15.5 7l5 5-5 5"/><path class="as" d="M13.6 5l-3.2 14"/>',
 'browser': '<rect x="3" y="4.5" width="18" height="15" rx="2"/><path d="M3 8.5h18M14 12h4.5M14 15h4.5"/><rect class="a" x="5.5" y="11" width="6" height="6" rx="1"/>',
 'clipboard': '<rect x="5" y="4.5" width="14" height="16.5" rx="2"/><rect x="9" y="3" width="6" height="3.2" rx="1" class="p"/><path class="as" d="M8.5 13l2.5 2.5 4.5-5"/>',
 'shield': '<path d="M12 3 19 6v5.5c0 4.6-3 8-7 9.5-4-1.5-7-4.9-7-9.5V6z"/><path class="as" d="M9 12l2.2 2.2 4-4.2"/>',
 'lock': '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/><circle class="a" cx="12" cy="15.4" r="1.6"/>',
 'layers': '<path class="a" d="M12 3.5 20.5 8 12 12.5 3.5 8z"/><path d="M3.5 12 12 16.5 20.5 12M3.5 16 12 20.5 20.5 16"/>',
 'growth': '<path d="M4.5 20v-5M10.5 20v-8M16.5 20V10"/><path class="as" d="M4 10.5l5-3.5 4 2 6.5-5M16.5 4h3v3"/>',
 'path': '<circle cx="5" cy="18.5" r="2"/><circle cx="12" cy="11.5" r="2"/><circle class="a" cx="19" cy="4.8" r="2.2"/><path stroke-dasharray="1.6 2.2" d="M6.5 17 10.5 13M13.5 10 17.4 6.4"/>',
 'partners': '<circle cx="9" cy="12" r="5.6"/><circle class="as" cx="15" cy="12" r="5.6"/>',
 'bulb': '<path d="M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2v.5h5v-.5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3zM9.8 19h4.4M10.6 21.5h2.8"/><path class="as" d="M10.4 10.4 12 12.6l1.6-2.2"/>',
 'chat': '<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v7a2.5 2.5 0 0 1-2.5 2.5H11l-4.5 4v-4A2.5 2.5 0 0 1 4 13.5z"/><circle class="a" cx="8.5" cy="10" r="1.1"/><circle class="a" cx="12" cy="10" r="1.1"/><circle class="a" cx="15.5" cy="10" r="1.1"/>',
 'sparkle': '<path class="a" d="M10 5c.6 3.8 2.4 5.6 6.2 6.2-3.8.6-5.6 2.4-6.2 6.2-.6-3.8-2.4-5.6-6.2-6.2C7.6 10.6 9.4 8.8 10 5z"/><path d="M18.3 3.5c.3 1.6.9 2.2 2.4 2.4-1.5.3-2.1.9-2.4 2.4-.3-1.5-.9-2.1-2.4-2.4 1.5-.2 2.1-.8 2.4-2.4zM18 15.5c.2 1.1.7 1.6 1.8 1.8-1.1.2-1.6.7-1.8 1.8-.2-1.1-.7-1.6-1.8-1.8 1.1-.2 1.6-.7 1.8-1.8z"/>',
 'pen': '<path d="M12 3 17.5 11.5 12 21 6.5 11.5z"/><path d="M12 13v8"/><circle class="a" cx="12" cy="11.2" r="1.6"/>',
 'grid': '<rect x="4" y="4" width="7" height="7" rx="1.6"/><rect class="a" x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/>',
 'doc': '<path d="M6 3.5h8l4 4v13H6z"/><path d="M14 3.5v4h4M9 12h6M9 15.5h6"/>',
 'phone': '<path d="M7.5 3.5h2.5l1.5 4-2 1.5a10 10 0 0 0 5.5 5.5l1.5-2 4 1.5v2.5a2 2 0 0 1-2 2A15 15 0 0 1 5.5 5.5a2 2 0 0 1 2-2z"/>',
 'people': '<circle cx="8.5" cy="8.5" r="2.8"/><path d="M3.5 18.5c0-3 2.2-5 5-5s5 2 5 5"/><circle cx="16.5" cy="9.5" r="2.3"/><path d="M15 13.8c2.9-.3 5.5 1.4 5.5 4.7"/>',
 'mail': '<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="M4 7l8 6 8-6"/>',
 'calendar': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 9.5h16M8.5 3v4M15.5 3v4"/><rect class="a" x="12.5" y="12.5" width="4" height="4" rx=".8"/>',
 'truck': '<path d="M3 6.5h11v10H3zM14 10h4l3 3.5v3h-7"/><circle cx="7" cy="17.5" r="1.8" class="p"/><circle cx="17" cy="17.5" r="1.8" class="p"/>',
 'cloud': '<path d="M7 18.5a4.5 4.5 0 0 1-.6-9 6 6 0 0 1 11.4 1.6A3.8 3.8 0 0 1 17.5 18.5z"/>',
 'building': '<path d="M4 20.5V7l7-3.5V20.5M11 9.5h9v11M2.5 20.5h19M7 9v.01M7 12.5v.01M7 16v.01M14.5 13v.01M17 13v.01M14.5 16.5v.01M17 16.5v.01"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'search': '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>',
 'coin': '<ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v5c0 1.7 3.1 3 7 3s7-1.3 7-3V7M5 12v5c0 1.7 3.1 3 7 3s7-1.3 7-3v-5"/>',
}

def icon(name, x, y, size=24, color=INK, width=1.7):
 s = size / 24
 return (f'<g transform="translate({x} {y}) scale({s:.4f})" fill="none" stroke="{color}" stroke-width="{width/s if s<1 else width:.2f}" stroke-linecap="round" stroke-linejoin="round">'
         + ICONS[name].replace('class="a"', f'fill="{COPPER}" stroke="{COPPER}"').replace('class="as"', f'stroke="{COPPER}"').replace('class="p"', f'fill="{PAPER}"')
         + '</g>')

def glyph(name, size=64):
 """Round glyph used beside page headings and in service lists."""
 return (f'<svg class="gs-glyph" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true" focusable="false">'
         f'<circle cx="32" cy="32" r="31" fill="{SAGE_LIGHT}" opacity=".55"/><circle cx="32" cy="32" r="31" fill="none" stroke="{LINE}"/>'
         + icon(name, 14, 14, 36, INK, 1.6) + '</svg>')

# ── Scene primitives ───────────────────────────────────────────────────────
def T(x, y, text, size=13, weight=600, fill=INK, anchor='start', spacing=0):
 return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(text)}</text>'

def bar(x, y, w, h=7, fill=INK, op=.14):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" opacity="{op}"/>'

def card(x, y, w, h, fill=PAPER, rx=12, shadow=True, stroke=LINE):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{' filter="url(#SID-sh)"' if shadow else ''}/>'

def appcard(x, y, w, h, name, label, sub=True):
 ih = 34
 out = card(x, y, w, h)
 out += f'<rect x="{x+12}" y="{y+(h-ih)/2}" width="{ih}" height="{ih}" rx="9" fill="{SAGE_LIGHT}" opacity=".7"/>'
 out += icon(name, x+12+5, y+(h-ih)/2+5, 24)
 if sub:
  out += T(x+56, y+h/2-2, label, 14) + bar(x+56, y+h/2+6, min(70, w-80), 6)
 else:
  out += T(x+56, y+h/2+5, label, 14)
 return out

def chip(x, y, label, fill=INK, color=PAPER, w=None, iconname=None):
 w = w or (len(label) * 7.2 + (52 if iconname else 28))
 out = f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="14" fill="{fill}"/>'
 if iconname:
  out += icon(iconname, x+9, y+5, 18, color, 1.8)
  out += T(x+33, y+18.5, label, 12.5, 650, color)
 else:
  out += T(x+w/2, y+18.5, label, 12.5, 650, color, 'middle')
 return out

def badge(cx, cy, name, r=24, fill=PAPER, color=INK):
 return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>' + icon(name, cx - r*.5, cy - r*.5, r, color, 1.8)

def tick(cx, cy, r=11, fill=SAGE_DEEP):
 return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>' + icon('check', cx - r*.62, cy - r*.62, r*1.24, PAPER, 2.6)

def link(d, flow=True):
 out = f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
 if flow:
  out += f'<path class="gs-flow" d="{d}" fill="none" stroke="{COPPER}" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="5 13"/>'
 return out

def rack(x, y, w, h, units=6, label=None):
 out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{INK}" filter="url(#SID-sh)"/>'
 uh = (h - 20) / units
 for i in range(units):
  uy = y + 10 + i * uh
  out += f'<rect x="{x+8}" y="{uy+2}" width="{w-16}" height="{uh-4}" rx="3" fill="#3a332d"/>'
  out += f'<circle cx="{x+17}" cy="{uy+uh/2}" r="2.2" fill="{COPPER if i % 3 == 0 else SAGE}"/>'
  out += f'<rect x="{x+26}" y="{uy+uh/2-1.5}" width="{w-44}" height="3" rx="1.5" fill="#5a5048"/>'
 if label:
  out += T(x + w/2, y + h + 22, label, 13, 650, INK, 'middle')
 return out

def doc(x, y, w, h, lines=4, accent=False):
 f = 16
 out = f'<path d="M{x} {y+8}a8 8 0 0 1 8-8h{w-8-f}l{f} {f}v{h-f-8}a8 8 0 0 1-8 8h{-(w-16)}a8 8 0 0 1-8-8z" fill="{PAPER}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>'
 out += f'<path d="M{x+w-f} {y}v{f-4}a4 4 0 0 0 4 4h{f-4}" fill="none" stroke="{LINE}" stroke-width="1.2"/>'
 for i in range(lines):
  out += bar(x+14, y+24+i*14, (w-28) * (0.95 if i % 3 else 0.6), 6, COPPER if (accent and i == 0) else INK, .5 if (accent and i == 0) else .14)
 return out

def frame(sid, inner, w=600, h=400, plate=True, label=''):
 defs = (f'<defs><filter id="{sid}-sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#5a3b22" flood-opacity=".13"/></filter>'
         f'<pattern id="{sid}-dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{INK}" opacity=".09"/></pattern></defs>')
 back = f'<rect width="{w}" height="{h}" rx="26" fill="{PLATE}"/><rect width="{w}" height="{h}" rx="26" fill="url(#{sid}-dots)"/>' if plate else ''
 role = f' role="img" aria-label="{escape(label, quote=True)}"' if label else ' aria-hidden="true"'
 return f'<svg class="gs-scene" viewBox="0 0 {w} {h}"{role} focusable="false">{defs}{back}{inner.replace("SID", sid)}</svg>'

def laptop(x, y, w, screen):
 h = w * .62
 out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{INK}" filter="url(#SID-sh)"/>'
 out += f'<rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" rx="5" fill="#2f2924"/>'
 out += screen
 out += f'<path d="M{x-26} {y+h}h{w+52}l-14 18h{-(w+24)}z" fill="#d9ccb7" stroke="{LINE}" stroke-width="1.2"/>'
 return out

def hub(cx, cy, r=44):
 return (f'<circle cx="{cx}" cy="{cy}" r="{r+14}" fill="{COPPER}" opacity=".12"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}" filter="url(#SID-sh)"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r-9}" fill="none" stroke="{COPPER}" stroke-width="1.5" opacity=".8"/>'
         + icon('sparkle', cx-18, cy-18, 36, PAPER, 1.5).replace(f'fill="{COPPER}" stroke="{COPPER}"', f'fill="{COPPER_LIGHT}" stroke="{COPPER_LIGHT}"'))
