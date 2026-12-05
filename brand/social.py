"""GitHub social-preview / share images (1280x640) from the site's art kit. Needs `firefox` (headless screenshot); run after scenes_grim.py."""
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import vector_logo as VL
CARDS = {
 "code":   ("GRIM", "-WORKS", "The intelligent working environment.", "Engineering, agents and workflows on your own models.", "code"),
 "browse": ("NET", "CTRL", "Agents that drive your real browser.", "Your tabs, your logins; sign-ins handed back.", "browse"),
 "agents": ("GRIM", "AGENTS", "Isolated agent workers for your business.", "Scheduling, permissions, memory, approved channels.", "agents"),
}
def page(a, b, line1, line2, scene):
    svg = open(os.path.join(HERE, f"out/scenes/{scene}.svg")).read().replace("<?xml", "<?xml")
    return f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:S3;src:url("file://{HERE}/site/fonts/SourceSans3VF-Upright.woff2");font-weight:200 900}}
html,body{{margin:0;width:1280px;height:640px;background:#f7efe2;font-family:S3,system-ui,sans-serif;color:#161311;overflow:hidden}}
.wrap{{display:flex;height:640px;align-items:center;padding:0 64px;gap:40px}}
.l{{flex:1}} .mark{{width:132px;margin-bottom:28px}}
h1{{white-space:nowrap;font-size:76px;line-height:1;font-weight:800;letter-spacing:-2px;margin:0}} h1 b{{color:#cb6d37}}
p{{font-size:32px;line-height:1.25;margin:26px 0 0;font-weight:600}} p.s{{font-size:23px;color:#5a5249;font-weight:500;margin-top:12px}}
.r{{width:600px;height:400px;border-radius:26px;overflow:hidden;box-shadow:0 18px 40px rgba(90,59,34,.18)}} .r svg{{width:600px;height:400px;display:block}}
.foot{{position:absolute;left:64px;bottom:28px;font-size:20px;font-weight:650;letter-spacing:3px;color:#5a5249}}
</style><div class=wrap><div class=l><div class=mark>{VL.mark_svg(size=132)}</div>
<h1><b>{a}</b>{'' if a=='NET' or b.startswith('-') else ' '}{b}</h1><p>{line1}</p><p class=s>{line2}</p></div><div class=r>{svg}</div></div><div class=foot>GRIMSTAC</div>'''
def main():
    os.makedirs(os.path.join(HERE, "out/social"), exist_ok=True)
    for name, (a, b, l1, l2, sc) in CARDS.items():
        html = os.path.join(os.path.expanduser("~/snapshots"), f"social-{name}.html"); os.makedirs(os.path.dirname(html), exist_ok=True)  # snap Firefox can only read under $HOME
        open(html, "w").write(page(a, b, l1, l2, sc))
        out = os.path.join(os.path.expanduser("~/snapshots"), f"social-{name}.png")
        subprocess.run(["firefox", "--headless", "--screenshot", out, "file://" + html, "--window-size=1280,640"], check=True, capture_output=True, timeout=120)
        shutil.move(out, os.path.join(HERE, f"out/social/{name}.png")); os.remove(html)
    print(sorted(os.listdir(os.path.join(HERE, "out/social"))))
if __name__ == "__main__": main()
