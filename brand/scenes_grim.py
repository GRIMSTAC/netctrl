"""GRIM product scenes, drawn with the grimstac.com art kit (site/art.py, site/scenes.py): same palette, primitives and 600x400 frame."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "site"))
from art import (INK, INK_SOFT, PAPER, LINE, SAGE, SAGE_LIGHT, SAGE_DEEP, COPPER, T, bar, card, appcard, chip, tick, link, doc, frame, laptop, hub, icon, rack)
import scenes as site_scenes

def browse():
    s = card(36, 44, 372, 292, PAPER, 16)
    s += f'<path d="M36 80h372" stroke="{LINE}"/><circle cx="56" cy="62" r="5" fill="{COPPER}"/><circle cx="72" cy="62" r="5" fill="{LINE}"/><circle cx="88" cy="62" r="5" fill="{LINE}"/>'
    # agent tab group: two tabs wrapped in a copper group marker
    s += f'<rect x="108" y="50" width="152" height="26" rx="13" fill="{COPPER}" opacity=".16"/><rect x="108" y="50" width="152" height="26" rx="13" fill="none" stroke="{COPPER}" stroke-width="1.4"/>'
    s += f'<rect x="114" y="54" width="68" height="18" rx="9" fill="{PAPER}"/>' + T(148, 67, 'Portal', 11.5, 650, INK, 'middle')
    s += f'<rect x="186" y="54" width="68" height="18" rx="9" fill="{PAPER}" opacity=".7"/>' + T(220, 67, 'Invoices', 11.5, 650, INK_SOFT, 'middle')
    s += f'<rect x="270" y="54" width="62" height="18" rx="9" fill="{SAGE_LIGHT}"/>' + T(301, 67, 'Yours', 11.5, 650, INK_SOFT, 'middle')
    # sign-in handed back to the person
    s += f'<rect x="96" y="104" width="196" height="196" rx="14" fill="#fff" stroke="{LINE}"/>'
    s += icon('lock', 176, 120, 36, INK, 1.6)
    s += T(194, 178, 'Sign in', 15, 700, INK, 'middle')
    s += f'<rect x="116" y="190" width="156" height="24" rx="7" fill="{PAPER}" stroke="{LINE}"/><rect x="116" y="222" width="156" height="24" rx="7" fill="{PAPER}" stroke="{LINE}"/>'
    s += bar(124, 199, 70, 6, INK, .25) + bar(124, 231, 54, 6, INK, .25)
    s += f'<rect x="146" y="262" width="96" height="26" rx="13" fill="{COPPER}"/>' + T(194, 279.5, 'Continue', 12.5, 700, PAPER, 'middle')
    # agent on the right
    s += link('M466 150Q440 190 408 200')
    s += hub(500, 130, 38) + T(500, 206, 'Agent', 13, 650, INK_SOFT, 'middle')
    s += chip(416, 244, 'You sign in', fill=INK, iconname='lock')
    s += chip(416, 284, 'Agent carries on', fill=SAGE_DEEP, iconname='check')
    return s

def code():
    screen = ''
    x0, y0 = 62, 88
    screen += f'<rect x="{x0}" y="{y0}" width="304" height="180" rx="5" fill="#2f2924"/>'
    screen += T(x0 + 14, y0 + 24, '> add retry to the sync job', 12, 650, '#f1e3d0')
    rows = [(SAGE, 190, '+'), (SAGE, 140, '+'), (COPPER, 210, '~'), (SAGE, 120, '+'), ('#6a5f55', 160, ' ')]
    for i, (c, w, m) in enumerate(rows):
        yy = y0 + 46 + i * 22
        screen += f'<rect x="{x0 + 14}" y="{yy}" width="276" height="16" rx="4" fill="{c}" opacity=".14"/>' + T(x0 + 20, yy + 12, m, 11, 700, c) + bar(x0 + 38, yy + 5, w, 6, c, .8)
    screen += f'<rect x="{x0 + 14}" y="{y0 + 160}" width="76" height="12" rx="6" fill="{COPPER}"/>'
    s = laptop(44, 70, 340, screen)
    s += link('M392 168H418')
    s += appcard(418, 56, 164, 56, 'server', 'Local models', False)
    s += appcard(418, 126, 164, 56, 'code', 'Your repos', False)
    s += appcard(418, 196, 164, 56, 'sparkle', 'Skills', False)
    s += chip(44, 330, 'Runs on your hardware', fill=INK, iconname='lock')
    s += chip(250, 330, 'You approve the changes', fill=SAGE_DEEP, iconname='check')
    return s


def how():
    scr = f'<rect x="46" y="136" width="126" height="68" rx="4" fill="#2f2924"/>' + T(56, 156, '> browse', 10.5, 650, '#f1e3d0') + bar(56, 168, 80, 5, SAGE, .8) + bar(56, 180, 58, 5, COPPER, .8)
    s = laptop(34, 124, 150, scr)
    s += T(109, 270, 'Agent terminal', 13, 650, INK_SOFT, 'middle')
    s += link('M196 178H252') + chip(204, 164, 'MCP', fill=INK, w=44)
    s += rack(262, 100, 76, 160, 5) + T(300, 292, 'Relay', 13, 650, INK_SOFT, 'middle')
    s += link('M350 178H410') + chip(344, 164, 'Add-on', fill=SAGE_DEEP, w=60)
    s += card(412, 120, 160, 120, PAPER, 12)
    s += f'<path d="M412 148h160" stroke="{LINE}"/><circle cx="428" cy="134" r="4" fill="{COPPER}"/><circle cx="441" cy="134" r="4" fill="{LINE}"/><circle cx="454" cy="134" r="4" fill="{LINE}"/>'
    s += f'<rect x="426" y="160" width="132" height="34" rx="8" fill="{SAGE_LIGHT}" opacity=".8"/>' + bar(436, 172, 70, 7, INK, .6) + bar(436, 183, 44, 5)
    s += f'<rect x="426" y="204" width="60" height="20" rx="10" fill="{COPPER}"/>' + bar(496, 211, 56, 6)
    s += T(492, 270, 'Your browser', 13, 650, INK_SOFT, 'middle')
    s += chip(170, 330, 'Runs on your machine, in your own profile', fill=INK, iconname='lock')
    return s

CUSTOM = {"browse": browse, "code": code, "how": how}
STYLE = '<style>@media (prefers-reduced-motion:no-preference){.gs-flow{animation:gsf 1.4s linear infinite}}@keyframes gsf{to{stroke-dashoffset:-18}}</style>'

def render(name, label=""):
    inner = CUSTOM[name]() if name in CUSTOM else site_scenes.SCENES[name]()
    svg = frame("s-" + name, inner, label=label)
    return svg.replace('<svg class="gs-scene" viewBox="0 0 600 400"', f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="400" viewBox="0 0 600 400"', 1).replace("<defs>", STYLE + "<defs>", 1) + "\n"

if __name__ == "__main__":
    os.makedirs("out/scenes", exist_ok=True)
    for n, lbl in (("code", "GRIM-WORKS engineering: an agent edits your repositories using your local models; you approve the changes"),
                   ("agents", "Incoming work goes to an agent, which drafts, books and files; people approve"),
                   ("gates", "Every agent action is checked and recorded: request, identity, policy, approval, action"),
                   ("autonomy", "Autonomy is earned with evidence: assist, act with approval, act within limits"),
                   ("browse", "NETCTRL: an agent works in its own tab group and hands sign-ins back to you"),
                   ("how", "The agent's terminal calls browse, the relay passes requests on, and the add-on drives your own browser"),
                   ("pipeline", "Brief, architecture, build, test, release: AI-assisted, human signed off")):
        open(f"out/scenes/{n}.svg", "w").write(render(n, lbl))
    print(sorted(os.listdir("out/scenes")))
