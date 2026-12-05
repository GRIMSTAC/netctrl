"""Regenerate a Tauri-style icons tree (packages/desktop/icons) from out/mark-1024.png.
Rewrites every square PNG at its existing size (iOS icons as opaque RGB), plus icon.ico and icon.icns.
Skips android/ (adaptive foreground/round icons need their own art) and icon.icon (Icon Composer bundle)."""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import importlib.util
spec = importlib.util.spec_from_file_location("build", os.path.join(HERE, "build.py")); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)

def dims(p):
    d = open(p, "rb").read(32); return struct.unpack(">II", d[16:24])
def main(root):
    w, h, master = B.decode(os.path.join(HERE, "out/mark-1024.png")); cache = {}; done = skipped = 0
    def at(z):
        if z not in cache: cache[z] = master if z == 1024 else B.resize(master, 1024, 1024, z, z)
        return cache[z]
    for dp, dn, fn in os.walk(root):
        if "android" in dp.split(os.sep) or dp.endswith("icon.icon") or "icon.icon" in dp: continue
        for f in fn:
            p = os.path.join(dp, f)
            if not f.endswith(".png"): continue
            a, b = dims(p)
            if a != b: print("skip non-square", p, a, b); skipped += 1; continue
            rows = at(a)
            if os.sep + "ios" in dp or dp.endswith("ios"):
                B.encode(p, a, a, [bytearray(c for i in range(0, len(r), 4) for c in r[i:i+3]) for r in rows], mode=2)
            else: B.encode(p, a, a, rows)
            done += 1
    pngs = lambda z: open(os.path.join(HERE, f"out/mark-{z}.png"), "rb").read()
    # icon.ico: PNG-in-ICO 16..256
    sizes = (16, 32, 48, 64, 128, 256); import io, tempfile
    def png_bytes(z):
        t = tempfile.mktemp(suffix=".png"); B.encode(t, z, z, at(z)); d = open(t, "rb").read(); os.remove(t); return d
    ims = [(z, png_bytes(z)) for z in sizes]
    hdr = struct.pack("<HHH", 0, 1, len(ims)); off = 6 + 16 * len(ims); ent = b""; data = b""
    for z, d in ims:
        ent += struct.pack("<BBBBHHII", 0 if z == 256 else z, 0 if z == 256 else z, 0, 0, 1, 32, len(d), off + len(data)); data += d
    for d in (root,) + tuple(os.path.join(root, x) for x in os.listdir(root) if os.path.isdir(os.path.join(root, x))):
        if os.path.exists(os.path.join(d, "icon.ico")): open(os.path.join(d, "icon.ico"), "wb").write(hdr + ent + data)
        if os.path.exists(os.path.join(d, "icon.icns")):
            parts = b"".join(t.encode() + struct.pack(">I", 8 + len(pb)) + pb for t, z in (("ic11", 32), ("ic12", 64), ("ic07", 128), ("ic13", 256), ("ic08", 256), ("ic14", 512), ("ic09", 512), ("ic10", 1024)) for pb in [png_bytes(z)])
            open(os.path.join(d, "icon.icns"), "wb").write(b"icns" + struct.pack(">I", 8 + len(parts)) + parts)
    print("png rewritten:", done, "skipped:", skipped)
if __name__ == "__main__": main(sys.argv[1])
