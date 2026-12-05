"""Editorial scenes for GRIMSTAC pages. Each returns an inline SVG (600x400 frame)."""
from art import (INK, INK_SOFT, PAPER, LINE, SAGE, SAGE_LIGHT, SAGE_DEEP, COPPER, COPPER_LIGHT,
                 T, bar, card, appcard, chip, badge, tick, link, rack, doc, frame, laptop, hub, icon)


def through(points):
 """Smooth path that passes exactly through every point (Catmull-Rom as cubic Béziers)."""
 d = f'M{points[0][0]:.1f} {points[0][1]:.1f}'
 for i in range(len(points) - 1):
  p0 = points[max(i - 1, 0)]; p1 = points[i]; p2 = points[i + 1]; p3 = points[min(i + 2, len(points) - 1)]
  c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
  c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
  d += f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
 return d


def consult():
 s = doc(150, 54, 250, 292, 0)
 s += T(176, 96, 'Opportunity review', 15, 700)
 s += bar(176, 108, 120, 6)
 for i, (h, c) in enumerate([(70, SAGE_LIGHT), (110, SAGE), (160, COPPER), (92, SAGE)]):
  s += f'<rect x="{184+i*48}" y="{306-h}" width="30" height="{h}" rx="6" fill="{c}"/>'
 s += f'<path d="M176 306h200" stroke="{LINE}" stroke-width="1.5"/>'
 s += card(40, 236, 170, 120)
 for i in range(3):
  s += tick(64, 266 + i*32, 9, SAGE_DEEP if i < 2 else LINE) + bar(82, 263 + i*32, 96 - i*14, 6)
 s += f'<circle cx="412" cy="196" r="66" fill="{PAPER}" fill-opacity=".55" stroke="{INK}" stroke-width="10" filter="url(#SID-sh)"/>'
 s += f'<path d="M458 244l62 62" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>'
 s += f'<path d="M372 222l26-24 18 12 34-36" fill="none" stroke="{COPPER}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
 s += chip(404, 330, 'Worth doing first', iconname='check')
 return s


def integrate():
 cx, cy = 300, 200
 cards = [(28, 46, 'people', 'CRM'), (392, 46, 'phone', 'Phones'), (28, 284, 'doc', 'Documents'), (392, 284, 'coin', 'Finance')]
 s = ''
 for x, y, *_ in cards:
  ex = x + 180 if x < cx else x
  s += link(f'M{ex} {y+35}H{cx + (-70 if x < cx else 70)}Q{cx + (-40 if x < cx else 40)} {y+35} {cx + (-30 if x < cx else 30)} {cy + (-30 if y < cy else 30)}')
 for x, y, n, l in cards:
  s += appcard(x, y, 180, 70, n, l)
 s += hub(cx, cy)
 return s


def manage():
 screen = ''
 pts = '150,236 190,222 230,228 270,196 310,204 350,170 390,178 430,150 470,156'
 screen += f'<polyline points="{pts}" fill="none" stroke="{SAGE}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
 screen += f'<circle cx="470" cy="156" r="7" fill="{COPPER}"/>'
 screen += bar(150, 100, 110, 8, PAPER, .5) + bar(150, 116, 70, 6, PAPER, .25)
 screen += f'<rect x="388" y="96" width="82" height="24" rx="12" fill="{SAGE_DEEP}"/>' + T(429, 112.5, 'Healthy', 12, 700, PAPER, 'middle')
 s = laptop(124, 70, 362, screen)
 s += badge(96, 120, 'cycle', 30) + badge(520, 300, 'shield', 30)
 s += chip(176, 340, 'New model tested and live', iconname='check', fill=SAGE_DEEP)
 return s


def deploy():
 s = card(60, 36, 480, 66)
 s += T(300, 64, 'Your applications and agents', 16, 700, INK, 'middle')
 s += bar(220, 76, 160, 6)
 for i, (x, label) in enumerate([(70, 'On premises'), (250, 'Dedicated hosting'), (430, 'Hybrid')]):
  s += link(f'M300 102V122Q300 136 {x+50 if i == 0 else x+50 if i == 1 else x+50} 136V170' if i != 1 else 'M300 102V170')
 s += f'<path d="M64 304h116v-74l-58-30-58 30z" fill="{PAPER}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>'
 s += rack(98, 234, 48, 64, 3)
 s += T(122, 334, 'On premises', 14, 700, INK, 'middle')
 s += card(246, 190, 108, 114, SAGE_LIGHT, 14)
 s += rack(266, 204, 30, 86, 4) + rack(304, 204, 30, 86, 4)
 s += T(300, 334, 'Dedicated hosting', 14, 700, INK, 'middle')
 s += rack(424, 216, 40, 88, 4)
 s += f'<path d="M488 248a24 24 0 0 1 2-47 32 32 0 0 1 60 8 20 20 0 0 1 2 39z" fill="{PAPER}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>'
 s += link('M466 262h54v-14', True)
 s += T(480, 334, 'Hybrid', 14, 700, INK, 'middle')
 s += chip(206, 356, 'Chosen for your data, cost and workload', fill=INK)
 return s


def agents():
 s = ''
 for i in range(3):
  s += card(40 + i*6, 120 - i*8 + 16, 150, 96, PAPER, 10, i == 2)
 s += icon('mail', 62, 136, 26) + bar(96, 140, 70, 7) + bar(62, 176, 110, 6) + bar(62, 190, 80, 6)
 s += T(115, 260, 'Incoming work', 13, 650, INK_SOFT, 'middle')
 s += link('M202 176H246')
 s += hub(300, 176, 44)
 s += T(300, 260, 'Agent', 13, 650, INK_SOFT, 'middle')
 s += link('M354 150Q380 92 410 84') + link('M354 176H410') + link('M354 202Q380 262 410 268')
 s += appcard(410, 54, 160, 60, 'mail', 'Reply drafted', False)
 s += appcard(410, 146, 160, 60, 'calendar', 'Job booked', False)
 s += appcard(410, 238, 160, 60, 'doc', 'Invoice filed', False)
 s += tick(560, 64, 11) + tick(560, 156, 11)
 s += chip(406, 314, 'Awaiting approval', fill=COPPER, iconname='people')
 return s


def value():
 s = T(146, 50, 'An AI add-on in every tool', 14, 700, INK_SOFT, 'middle')
 tools = ['Chat assistant', 'Office AI add-on', 'CRM AI add-on', 'Help desk AI', 'Meeting AI']
 for i, t in enumerate(tools):
  y = 70 + i*56
  s += card(40, y, 212, 44, PAPER, 10)
  s += icon('people', 52, y+10, 24, INK_SOFT) + T(84, y+27, t, 13.5, 650)
  s += f'<text x="236" y="{y+27}" font-family="\'Source Sans 3\',sans-serif" font-size="12" font-weight="700" fill="{COPPER}" text-anchor="end">$/seat</text>'
 for i in range(5):
  s += link(f'M252 {92+i*56}C300 {92+i*56} 300 210 340 210')
 s += card(340, 128, 224, 164, '#2b2520', 16, True, '#2b2520')
 s += icon('layers', 362, 148, 30, PAPER, 1.7)
 s += T(362, 206, 'One shared', 17, 700, PAPER) + T(362, 228, 'environment', 17, 700, PAPER)
 s += T(362, 254, 'Every team. Your models.', 12.5, 600, COPPER_LIGHT)
 s += T(362, 274, 'Connected to your software.', 12.5, 600, COPPER_LIGHT)
 s += chip(372, 318, 'Add-ons replaced', fill=SAGE_DEEP, iconname='check')
 return s


def sovereignty():
 s = f'<rect x="40" y="42" width="350" height="300" rx="24" fill="{SAGE_LIGHT}" fill-opacity=".45" stroke="{SAGE_DEEP}" stroke-width="2" stroke-dasharray="8 8"/>'
 s += T(64, 74, 'Your environment', 14, 700, SAGE_DEEP)
 s += rack(70, 110, 74, 150, 6)
 s += card(170, 104, 192, 62) + icon('layers', 184, 123, 24) + T(218, 140, 'Open-weight models', 13.5, 650)
 s += card(170, 180, 192, 62) + icon('doc', 184, 199, 24) + T(218, 216, 'Your data stays here', 13.5, 650)
 s += card(170, 256, 192, 62) + icon('agent', 184, 275, 24) + T(218, 292, 'Your applications', 13.5, 650)
 s += badge(390, 192, 'lock', 30, PAPER)
 s += link('M420 192H470')
 s += f'<path d="M482 214a26 26 0 0 1 2-52 36 36 0 0 1 68 8 22 22 0 0 1 2 44z" fill="{PAPER}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>'
 s += T(518, 244, 'Approved services', 12.5, 650, INK_SOFT, 'middle') + T(518, 260, 'only', 12.5, 650, INK_SOFT, 'middle')
 s += chip(64, 358, 'Swap models or vendors any time', fill=INK, iconname='cycle')
 return s


def apps():
 s = card(40, 40, 360, 300, PAPER, 16)
 s += f'<path d="M40 82h360" stroke="{LINE}"/><circle cx="62" cy="61" r="5" fill="{COPPER}"/><circle cx="80" cy="61" r="5" fill="{LINE}"/><circle cx="98" cy="61" r="5" fill="{LINE}"/>'
 s += f'<rect x="56" y="98" width="96" height="226" rx="10" fill="{SAGE_LIGHT}" opacity=".6"/>'
 for i in range(5):
  s += bar(70, 118 + i*24, 62 - (i % 2)*16, 7, SAGE_DEEP if i == 1 else INK, .5 if i == 1 else .18)
 s += card(166, 98, 218, 104, '#fff', 10, False) + T(182, 124, 'Jobs this week', 13.5, 700)
 for i, h in enumerate([34, 52, 44, 66, 58]):
  s += f'<rect x="{186+i*36}" y="{186-h}" width="20" height="{h}" rx="4" fill="{COPPER if i == 3 else SAGE}"/>'
 s += card(166, 214, 104, 110, '#fff', 10, False) + icon('agent', 180, 228, 24) + bar(180, 266, 70, 6) + bar(180, 280, 50, 6)
 s += card(280, 214, 104, 110, '#fff', 10, False) + icon('doc', 294, 228, 24) + bar(294, 266, 70, 6) + bar(294, 280, 50, 6)
 for i, (n, l) in enumerate([('code', 'Built for you'), ('lock', 'Owned by you'), ('people', 'Used by every team')]):
  s += chip(398, 110 + i*64, l, fill=INK if i else COPPER, iconname=n, w=172)
 return s


def knowledge():
 s = card(40, 50, 330, 54, PAPER, 27)
 s += icon('search', 58, 65, 24, INK_SOFT) + T(92, 83, 'What is our refund policy for…', 14, 600, INK_SOFT)
 s += card(40, 124, 330, 200, PAPER, 14)
 s += icon('sparkle', 58, 142, 24) + T(92, 160, 'Answer', 14, 700)
 for i in range(4):
  s += bar(58, 184 + i*18, 290 - (i == 3)*120, 7)
 s += chip(58, 270, 'Policy manual, p.12', fill=SAGE_LIGHT, color=INK, iconname='doc')
 s += link('M370 284C420 284 410 120 452 120') + link('M370 284C420 284 420 219 462 219') + link('M370 284C420 284 420 305 462 305')
 s += doc(452, 80, 104, 80, 3, True) + doc(462, 184, 94, 70, 3) + doc(462, 270, 94, 70, 3)
 s += chip(44, 344, 'Only what this person may see', fill=INK, iconname='lock')
 return s


def operations():
 steps = [(40, 'phone', 'Call received'), (170, 'people', 'Customer found'), (300, 'calendar', 'Job scheduled'), (430, 'truck', 'Crew dispatched')]
 s = link('M100 196H490')
 for i, (x, n, l) in enumerate(steps):
  s += f'<circle cx="{x+60}" cy="196" r="36" fill="{INK if i == 3 else PAPER}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>'
  s += icon(n, x+44, 180, 32, PAPER if i == 3 else INK, 1.6)
  s += T(x+60, 260, l, 13.5, 700, INK, 'middle')
  if i < 3:
   s += tick(x+88, 166, 10)
 s += card(150, 296, 300, 64, PAPER, 12)
 s += icon('people', 168, 314, 26, COPPER) + T(204, 324, 'Your team steps in to approve', 13.5, 650) + bar(204, 334, 140, 6)
 s += card(186, 58, 228, 64, PAPER, 12) + icon('doc', 202, 76, 26) + T(238, 86, 'Every change recorded', 13.5, 650) + bar(238, 96, 110, 6)
 return s


def conversations():
 s = f'<circle cx="112" cy="190" r="70" fill="{SAGE_LIGHT}" opacity=".6"/>'
 s += icon('phone', 72, 150, 80, INK, 1.4)
 for i, r in enumerate([92, 112]):
  s += f'<path d="M{112+r*.7} {190-r*.7}a{r} {r} 0 0 1 0 {r*1.4}" fill="none" stroke="{COPPER}" stroke-width="3" stroke-linecap="round" opacity="{.8 - i*.35}"/>'
 s += card(250, 56, 300, 86, PAPER, 16) + T(270, 86, 'Caller', 12, 700, INK_SOFT) + T(270, 108, '“I need to move my booking.”', 15, 600) + bar(270, 120, 140, 6)
 s += card(250, 160, 300, 108, '#2b2520', 16, True, '#2b2520') + icon('sparkle', 268, 176, 22, PAPER) + T(298, 192, 'Context attached', 13, 700, COPPER_LIGHT)
 for i, t in enumerate(['Booking Thu 2pm, account verified', 'Prefers mornings, last visit March']):
  s += T(270, 220 + i*24, t, 13, 600, PAPER)
 s += link('M400 268V300')
 s += chip(300, 304, 'Passed to Sam in bookings', fill=SAGE_DEEP, iconname='people')
 return s


def roadmap():
 s = link('M60 300C160 300 160 200 260 200S380 110 520 110')
 pts = [(60, 300, 'Today'), (260, 200, 'Pilot'), (520, 110, 'Scale')]
 for i, (x, y, l) in enumerate(pts):
  s += f'<circle cx="{x}" cy="{y}" r="{14 if i < 2 else 18}" fill="{COPPER if i == 2 else PAPER}" stroke="{INK}" stroke-width="3"/>'
  s += T(x, y + 42 if i < 2 else y - 30, l, 14, 700, INK, 'middle')
 s += card(330, 238, 220, 108, PAPER, 14) + T(350, 266, 'Recommendation', 14, 700)
 for i in range(3):
  s += tick(360, 290 + i*20, 7) + bar(374, 287 + i*20, 140 - i*30, 6)
 s += card(50, 60, 180, 100, PAPER, 14) + icon('coin', 66, 76, 26) + T(102, 94, 'Costs to run', 13.5, 650) + bar(66, 116, 140, 6) + bar(66, 132, 100, 6)
 return s


def report():
 s = doc(60, 40, 260, 320, 0)
 s += T(84, 82, 'AI assessment', 16, 700) + bar(84, 94, 110, 6)
 for i, (w, c) in enumerate([(180, COPPER), (140, SAGE), (110, SAGE), (70, SAGE_LIGHT)]):
  s += T(84, 132 + i*36, f'Opportunity {chr(65+i)}', 12, 650, INK_SOFT) + f'<rect x="84" y="{138+i*36}" width="{w}" height="10" rx="5" fill="{c}"/>'
 s += card(340, 70, 210, 120, PAPER, 14) + T(360, 98, 'Cost to build and run', 13, 700)
 s += f'<circle cx="400" cy="150" r="30" fill="{SAGE_LIGHT}"/><path d="M400 150V120a30 30 0 0 1 28 40z" fill="{COPPER}"/>'
 s += bar(446, 136, 80, 6) + bar(446, 152, 60, 6)
 s += card(340, 210, 210, 110, PAPER, 14) + T(360, 238, 'Staged plan', 13, 700)
 for i in range(3):
  s += f'<rect x="{360+i*62}" y="256" width="52" height="40" rx="8" fill="{SAGE_DEEP if i == 0 else SAGE_LIGHT}"/>'
 return s


def gates():
 steps = [('people', 'Request'), ('lock', 'Identity'), ('shield', 'Policy'), ('check', 'Approval'), ('sparkle', 'Action')]
 s = link('M70 170H530')
 for i, (n, l) in enumerate(steps):
  x = 70 + i*115
  fill = INK if i == 4 else PAPER
  s += f'<rect x="{x-38}" y="132" width="76" height="76" rx="20" fill="{fill}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>'
  s += icon(n, x-17, 153, 34, PAPER if i == 4 else (COPPER if i == 3 else INK), 1.7)
  s += T(x, 236, l, 13.5, 700, INK, 'middle')
 s += card(70, 270, 460, 84, PAPER, 14) + icon('doc', 90, 294, 28) + T(132, 306, 'Audit record', 14, 700)
 for i in range(3):
  s += bar(132 + i*130, 322, 110, 6)
 s += chip(198, 72, 'Every step checked and recorded', fill=SAGE_DEEP, iconname='check')
 return s


def autonomy():
 levels = [('Assist', 'Drafts and suggests', SAGE_LIGHT), ('Act with approval', 'Your team signs off', SAGE), ('Act within limits', 'Routine work, fully handled', COPPER)]
 s = ''
 for i, (t, sub, c) in enumerate(levels):
  y = 252 - i*86
  x = 50 + i*36
  s += card(x, y, 300, 70, PAPER, 14)
  s += f'<rect x="{x+14}" y="{y+14}" width="42" height="42" rx="12" fill="{c}"/>' + icon(['agent', 'people', 'sparkle'][i], x+23, y+23, 24, INK if i < 2 else PAPER)
  s += T(x+70, y+32, t, 15, 700) + T(x+70, y+52, sub, 12.5, 600, INK_SOFT)
 s += f'<path d="M490 330V86" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><path d="M480 98l10-14 10 14" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
 s += T(508, 196, 'Autonomy', 14, 700) + T(508, 216, 'earned with', 12.5, 600, INK_SOFT) + T(508, 232, 'evidence', 12.5, 600, INK_SOFT)
 return s


def capacity():
 s = rack(70, 60, 120, 270, 8)
 s += T(130, 362, 'Your capacity', 13.5, 700, INK, 'middle')
 models = [('Reasoning model', COPPER), ('Document model', SAGE), ('Speech model', SAGE), ('Search index', SAGE_LIGHT)]
 for i, (m, c) in enumerate(models):
  y = 70 + i*68
  s += link(f'M190 {y+28}H250')
  s += card(250, y, 220, 56, PAPER, 12) + f'<rect x="264" y="{y+14}" width="28" height="28" rx="8" fill="{c}"/>' + T(304, y+33, m, 14, 650)
 s += chip(250, 346, 'Upgraded as better models arrive', fill=INK, iconname='cycle')
 s += badge(520, 120, 'lock', 28) + badge(520, 210, 'growth', 28)
 return s


def upgrade_cycle():
 cx, cy, r = 300, 200, 128
 s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="2.4"/>'
 s += f'<circle class="gs-flow" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{COPPER}" stroke-width="2.4" stroke-dasharray="5 13"/>'
 stages = [(0, 'search', 'Evaluate'), (90, 'clipboard', 'Test on your work'), (180, 'cycle', 'Roll out'), (270, 'growth', 'Monitor')]
 import math
 for ang, n, l in stages:
  a = math.radians(ang - 90)
  x, y = cx + r*math.cos(a), cy + r*math.sin(a)
  s += badge(round(x), round(y), n, 30)
  ly = y + (-42 if ang == 0 else 52)
  s += T(round(x), round(ly), l, 13.5, 700, INK, 'middle')
 s += hub(cx, cy, 40)
 return s


def pipeline():
 steps = [('doc', 'Brief'), ('layers', 'Architecture'), ('code', 'Build'), ('check', 'Test'), ('sparkle', 'Release')]
 s = link('M80 180H520')
 for i, (n, l) in enumerate(steps):
  x = 80 + i*110
  y = 180 + (0 if i in (0, 2, 4) else (-34 if i == 1 else 26)) * 0
  s += f'<circle cx="{x}" cy="{y}" r="34" fill="{INK if i == 4 else PAPER}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>' + icon(n, x-15, y-15, 30, PAPER if i == 4 else INK, 1.7)
  s += T(x, y+60, l, 13.5, 700, INK, 'middle')
 s += card(150, 280, 300, 70, PAPER, 14) + icon('people', 170, 302, 26, COPPER) + T(206, 312, 'Engineer reviewed and accountable', 13.5, 650) + bar(206, 324, 150, 6)
 s += chip(200, 70, 'AI-assisted, human signed off', fill=SAGE_DEEP, iconname='check')
 return s


def site_mock():
 s = card(40, 40, 380, 280, PAPER, 16)
 s += f'<path d="M40 76h380" stroke="{LINE}"/><circle cx="60" cy="58" r="5" fill="{COPPER}"/><circle cx="76" cy="58" r="5" fill="{LINE}"/><circle cx="92" cy="58" r="5" fill="{LINE}"/>'
 s += f'<rect x="60" y="94" width="340" height="110" rx="10" fill="{SAGE_LIGHT}" opacity=".7"/>'
 s += bar(80, 122, 170, 12, INK, .7) + bar(80, 146, 120, 7) + f'<rect x="80" y="166" width="86" height="24" rx="12" fill="{COPPER}"/>'
 for i in range(3):
  s += f'<rect x="{60+i*116}" y="218" width="104" height="86" rx="10" fill="#fff" stroke="{LINE}"/>' + bar(74+i*116, 236, 60, 7, INK, .3) + bar(74+i*116, 254, 76, 6) + bar(74+i*116, 268, 50, 6)
 s += f'<rect x="440" y="110" width="124" height="240" rx="22" fill="{INK}" filter="url(#SID-sh)"/><rect x="450" y="126" width="104" height="208" rx="12" fill="{PAPER}"/>'
 s += f'<rect x="460" y="140" width="84" height="64" rx="8" fill="{SAGE_LIGHT}"/>' + bar(460, 218, 70, 8, INK, .6) + bar(460, 234, 84, 6) + bar(460, 248, 60, 6) + f'<rect x="460" y="270" width="60" height="20" rx="10" fill="{COPPER}"/>'
 return s


def brand_mock():
 s = card(40, 40, 250, 300, PAPER, 16)
 s += f'<rect x="80" y="80" width="170" height="130" rx="14" fill="{INK}"/>' + icon('grid', 135, 115, 60, COPPER_LIGHT, 1.6)
 s += T(165, 246, 'Your brand', 20, 700, INK, 'middle') + bar(110, 262, 110, 6)
 for i, c in enumerate([INK, COPPER, SAGE, SAGE_LIGHT, PAPER]):
  s += f'<circle cx="{350+i*44 if i < 4 else 350}" cy="{90 if i < 4 else 90}" r="18" fill="{c}" stroke="{LINE}"/>' if i < 4 else ''
 s += card(320, 140, 240, 200, PAPER, 16)
 s += T(342, 186, 'Aa', 44, 500, INK) + bar(342, 210, 180, 8, INK, .5) + bar(342, 230, 150, 6) + bar(342, 246, 170, 6) + bar(342, 262, 120, 6)
 s += f'<rect x="342" y="286" width="90" height="28" rx="14" fill="{COPPER}"/>'
 return s


def layer_stack():
 layers = [('people', 'Your people', PAPER), ('agent', 'Applications and agents', PAPER), ('layers', 'Models, open and commercial', SAGE_LIGHT), ('server', 'Infrastructure you choose', '#2b2520')]
 s = ''
 for i, (n, l, c) in enumerate(layers):
  y = 48 + i*80
  dark = i == 3
  s += card(80, y, 360, 64, c, 14, True, '#2b2520' if dark else LINE)
  s += icon(n, 102, y+18, 28, PAPER if dark else INK, 1.6) + T(146, y+38, l, 15, 700, PAPER if dark else INK)
 s += f'<path d="M476 84V320" stroke="{LINE}" stroke-width="2.4" stroke-dasharray="4 7" stroke-linecap="round"/>'
 s += badge(490, 208, 'cycle', 28)
 s += T(528, 196, 'Swap any', 13, 700) + T(528, 214, 'layer', 13, 700) + T(528, 232, 'later', 13, 700)
 return s


def info_path():
 steps = [('chat', 'Prompt'), ('layers', 'Model'), ('doc', 'Logs'), ('server', 'Backups'), ('people', 'Support access')]
 s = link('M70 160H530')
 for i, (n, l) in enumerate(steps):
  x = 70 + i*115
  s += f'<circle cx="{x}" cy="160" r="32" fill="{PAPER}" stroke="{LINE}" stroke-width="1.2" filter="url(#SID-sh)"/>' + icon(n, x-15, 145, 30)
  s += T(x, 220, l, 13.5, 700, INK, 'middle') + tick(x+24, 134, 10)
 s += f'<rect x="36" y="94" width="528" height="150" rx="24" fill="none" stroke="{SAGE_DEEP}" stroke-width="2" stroke-dasharray="8 8"/>'
 s += T(56, 84, 'Every path traced', 14, 700, SAGE_DEEP)
 s += card(130, 278, 340, 70, PAPER, 14) + icon('lock', 150, 300, 26, COPPER) + T(188, 310, 'Retention and routing rules set', 13.5, 650) + bar(188, 322, 160, 6)
 return s


def cost_curve():
 s = f'<path d="M70 320H540M70 320V60" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
 s += f'<path d="M70 300L540 90" fill="none" stroke="{COPPER}" stroke-width="5" stroke-linecap="round"/>'
 s += f'<path d="M70 210L150 200L540 172" fill="none" stroke="{SAGE_DEEP}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
 s += chip(330, 70, 'Renting per seat', fill=COPPER, w=146)
 s += chip(360, 200, 'Owned and managed', fill=SAGE_DEEP, w=160)
 s += T(70, 348, 'Year one', 13, 650, INK_SOFT) + T(540, 348, 'Year five', 13, 650, INK_SOFT, 'end')
 s += T(62, 64, 'Cost', 13, 650, INK_SOFT, 'end')
 s += T(90, 236, 'Upfront investment', 12.5, 650, SAGE_DEEP)
 return s


def journey():
 labels = ['Discover', 'Design', 'Agree', 'Build', 'Test', 'Launch', 'Improve']
 xs = [60, 140, 220, 300, 380, 460, 540]
 ys = [250, 190, 150, 210, 250, 180, 160]
 s = link(through(list(zip(xs, ys))))
 for i, (x, y, l) in enumerate(zip(xs, ys, labels)):
  s += f'<circle cx="{x}" cy="{y}" r="{14 if i < 6 else 18}" fill="{COPPER if i == 6 else PAPER}" stroke="{INK}" stroke-width="3"/>'
  s += T(x, y + 42, l, 13.5, 700, INK, 'middle')
 s += chip(180, 330, 'One team from first call to running system', fill=INK)
 return s


def partnership():
 s = card(50, 90, 230, 220, PAPER, 18) + T(165, 126, 'Your services', 15, 700, INK, 'middle')
 for i, (n, l) in enumerate([('people', 'Client relationship'), ('server', 'Managed IT'), ('chat', 'Support desk')]):
  s += icon(n, 74, 146 + i*48, 24) + T(108, 164 + i*48, l, 13.5, 650)
 s += card(320, 90, 230, 220, '#2b2520', 18, True, '#2b2520') + T(435, 126, 'GRIMSTAC', 15, 700, COPPER_LIGHT, 'middle')
 for i, (n, l) in enumerate([('agent', 'AI and agents'), ('nodes', 'Integration'), ('cycle', 'Ongoing AI services')]):
  s += icon(n, 344, 146 + i*48, 24, PAPER) + T(378, 164 + i*48, l, 13.5, 650, PAPER)
 s += f'<circle cx="300" cy="200" r="26" fill="{COPPER}" filter="url(#SID-sh)"/>' + icon('partners', 286, 186, 28, PAPER, 2)
 s += chip(170, 336, 'More for your clients, one clear role each', fill=SAGE_DEEP, w=260)
 return s


def guides():
 s = ''
 items = [('compass', 'Are you ready for AI?'), ('shield', 'Who can see and do what?'), ('server', 'Where should it run?'), ('growth', 'What does it really cost?')]
 for i, (n, l) in enumerate(items):
  x, y = 50 + (i % 2) * 260, 60 + (i // 2) * 150
  s += card(x, y, 240, 130, PAPER, 16) + f'<rect x="{x+18}" y="{y+18}" width="44" height="44" rx="12" fill="{SAGE_LIGHT}"/>' + icon(n, x+28, y+28, 24)
  s += T(x+18, y+90, l, 14, 700) + bar(x+18, y+104, 150, 6)
 return s


def correspondence():
 s = card(60, 70, 300, 200, PAPER, 18)
 s += f'<path d="M60 88l150 100 150-100" fill="none" stroke="{LINE}" stroke-width="2"/>'
 s += f'<circle cx="352" cy="78" r="22" fill="{COPPER}" filter="url(#SID-sh)"/>' + icon('check', 341, 67, 22, PAPER, 2.6)
 s += card(250, 230, 290, 110, '#2b2520', 18, True, '#2b2520') + T(274, 266, 'We’ll reply to arrange', 15, 700, PAPER) + T(274, 290, 'a conversation.', 15, 700, PAPER) + bar(274, 308, 120, 6, PAPER, .3)
 return s


def bus():
 left = [('people', 'CRM'), ('phone', 'Phones'), ('mail', 'Email')]
 right = [('coin', 'Finance'), ('doc', 'Documents'), ('calendar', 'Scheduling')]
 s = f'<rect x="262" y="40" width="76" height="320" rx="38" fill="{INK}" filter="url(#SID-sh)"/>'
 s += f'<rect x="276" y="56" width="48" height="288" rx="24" fill="none" stroke="{COPPER}" stroke-width="1.5" opacity=".7"/>'
 s += icon('nodes', 284, 186, 32, COPPER_LIGHT, 1.6)
 for i, (n, l) in enumerate(left):
  y = 64 + i*104
  s += link(f'M200 {y+33}H262') + appcard(40, y, 160, 66, n, l)
 for i, (n, l) in enumerate(right):
  y = 64 + i*104
  s += link(f'M338 {y+33}H400') + appcard(400, y, 160, 66, n, l)
 return s


def services_map():
 import math
 names = [('compass', 'Advice'), ('nodes', 'Integration'), ('agent', 'Agents'), ('server', 'Infrastructure'), ('cycle', 'Management'), ('code', 'Software'), ('browser', 'Digital')]
 cx, cy, r = 300, 196, 140
 s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 8"/>'
 for i, (n, l) in enumerate(names):
  a = math.radians(-90 + i * 360 / len(names))
  x, y = cx + r*math.cos(a), cy + r*math.sin(a)
  s += link(f'M{cx} {cy}L{x:.0f} {y:.0f}')
 s += hub(cx, cy, 46)
 for i, (n, l) in enumerate(names):
  a = math.radians(-90 + i * 360 / len(names))
  x, y = cx + r*math.cos(a), cy + r*math.sin(a)
  s += badge(round(x), round(y), n, 26)
  s += T(round(x), round(y + (44 if y > cy - 20 else -36)), l, 13, 700, INK, 'middle')
 return s


SCENES = {k: v for k, v in globals().items() if callable(v) and v.__module__ == __name__}


def scene(name, label=''):
 return frame('s-' + name, SCENES[name](), label=label)
