#!/usr/bin/env python3
"""GRIMSTAC brand kit generator (pure stdlib). Input: official logo PNGs in brand/official/ (from the grimstac.com site source).
Output in brand/out/: icon tiles, dark/light recoloured marks, and README banner SVGs (official mark + block-letter product name)."""
import os, struct, zlib
C=dict(deep="#161311",ink="#161311",cream="#F7EFE2",sand="#F1E3D0",copper="#CB6D37",shadowDark="#3A332C")
G=dict(G=["█▀▀▀","█_^█","▀▀▀▀"],R=["█▀▀█","█▀▀▄","▀__▀"],I=["▀█▀▀","_█__","▀▀▀▀"],M=["█▀▄▀█","█___█","▀___▀"],
 C=["█▀▀▀","█___","▀▀▀▀"],O=["█▀▀█","█__█","▀▀▀▀"],D=["█▀▀▄","█__█","▀▀▀▀"],E=["█▀▀▀","█▀▀_","▀▀▀▀"],
 B=["█▀▀▄","█▀▀▄","▀▀▀▀"],W=["█___█","█_█_█","▀▀▀▀▀"],S=["▄▀▀▀","_▀▀▄","▀▀▀_"],A=["█▀▀█","█▀▀█","▀__▀"],N=["█▀▄█","█_▀█","▀__▀"],T=["▀▀█▀▀","__█__","__▀__"],L=["█___","█___","▀▀▀▀"],K=["█_▄▀","█▀▄_","▀__▀"],**{"-":["___","▀▀▀","___"]})
word=lambda w:[" ".join(G[c][r] for c in w) for r in range(3)]
def wordmark(w,fg,sh,u,x0,y0):
    o=[]
    for ry,row in enumerate(word(w)):
        for cx,ch in enumerate(row):
            x,y=x0+cx*u,y0+ry*2*u
            r=lambda xx,yy,ww,hh,f:o.append(f'<rect x="{xx}" y="{yy}" width="{ww}" height="{hh}" fill="{f}"/>')
            if ch=="█": r(x,y,u,2*u,fg)
            elif ch=="▀": r(x,y,u,u,fg)
            elif ch=="▄": r(x,y+u,u,u,fg)
            elif ch=="^": r(x,y,u,u,fg)   # shadow cells ("_") are intentionally not drawn in SVG: cleaner, crisp wordmark
    return "".join(o)

import base64,zlib,struct
OFF="official/"
def decode(path):
    d=open(path,"rb").read();p=8;idat=b""
    while p<len(d):
        n,t=struct.unpack(">I4s",d[p:p+8]);c=d[p+8:p+8+n];p+=12+n
        if t==b"IHDR":w,h,bd,ct=struct.unpack(">IIBB",c[:10])
        if t==b"IDAT":idat+=c
    assert bd==8 and ct==6
    raw=zlib.decompress(idat);bpp=4;st=w*bpp;prev=bytearray(st);rows=[];o=0
    for y in range(h):
        f=raw[o];row=bytearray(raw[o+1:o+1+st]);o+=1+st
        for i in range(st):
            a=row[i-bpp] if i>=bpp else 0;b=prev[i];c=prev[i-bpp] if i>=bpp else 0
            if f==1:row[i]=(row[i]+a)&255
            elif f==2:row[i]=(row[i]+b)&255
            elif f==3:row[i]=(row[i]+(a+b)//2)&255
            elif f==4:
                pa=abs(b-c);pb=abs(a-c);pc=abs(a+b-2*c);pr=a if pa<=pb and pa<=pc else (b if pb<=pc else c);row[i]=(row[i]+pr)&255
        prev=row;rows.append(row)
    return w,h,rows
def encode(path,w,h,rows,mode=6):
    ch=lambda t,d:struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
    raw=b"".join(b"\x00"+bytes(r) for r in rows)
    open(path,"wb").write(b"\x89PNG\r\n\x1a\n"+ch(b"IHDR",struct.pack(">IIBBBBB",w,h,8,mode,0,0,0))+ch(b"IDAT",zlib.compress(raw,9))+ch(b"IEND",b""))
def hexrgb(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))
def recolor_dark(rows,w,fg):
    """Black ink -> fg (cream); the gold squares are left alone. Soft edges keep their alpha."""
    out=[]
    for r in rows:
        n=bytearray(r)
        for x in range(0,len(r),4):
            R,G,B=r[x],r[x+1],r[x+2]
            if max(R,G,B)<150 and max(R,G,B)-min(R,G,B)<50:
                k=1-max(R,G,B)/150
                n[x],n[x+1],n[x+2]=(int(fg[0]*k+R*(1-k)),int(fg[1]*k+G*(1-k)),int(fg[2]*k+B*(1-k)))
        out.append(n)
    return out
def resize(rows,w,h,nw,nh):
    """Area-average resize, premultiplied alpha."""
    out=[]
    for ny in range(nh):
        y0=ny*h/nh;y1=(ny+1)*h/nh;orow=bytearray(nw*4)
        ys=[(y,min(y+1,y1)-max(y,y0)) for y in range(int(y0),min(int(y1)+1,h)) if min(y+1,y1)-max(y,y0)>1e-9]
        for nx in range(nw):
            x0=nx*w/nw;x1=(nx+1)*w/nw
            xs=[(x,min(x+1,x1)-max(x,x0)) for x in range(int(x0),min(int(x1)+1,w)) if min(x+1,x1)-max(x,x0)>1e-9]
            a=r=g=b=wt=0.0
            for y,wy in ys:
                row=rows[y]
                for x,wx in xs:
                    k=wx*wy;al=row[x*4+3]*k;a+=al;r+=row[x*4]*al;g+=row[x*4+1]*al;b+=row[x*4+2]*al;wt+=k
            if a>0:orow[nx*4:nx*4+4]=bytes((int(r/a),int(g/a),int(b/a),int(a/wt)))
        out.append(orow)
    return out
def composite(fg,fw,fh,bg,size,pad):
    """Centre fg (RGBA rows) on a size x size opaque tile of colour bg, fitting within size-2*pad."""
    s=min((size-2*pad)/fw,(size-2*pad)/fh);nw=max(1,round(fw*s));nh=max(1,round(fh*s))
    small=resize(fg,fw,fh,nw,nh);ox=(size-nw)//2;oy=(size-nh)//2
    rows=[]
    for y in range(size):
        row=bytearray(bytes(bg)*size)
        if oy<=y<oy+nh:
            sr=small[y-oy]
            for x in range(nw):
                a=sr[x*4+3]
                if a:
                    i=(ox+x)*3
                    for c in range(3):row[i+c]=(sr[x*4+c]*a+row[i+c]*(255-a))//255
        rows.append(row)
    return rows
def b64png(rows,w,h):
    import io,tempfile,os
    p=tempfile.mktemp(suffix=".png");encode(p,w,h,rows);d=open(p,"rb").read();os.remove(p);return base64.b64encode(d).decode()
def main():
    os.makedirs("out",exist_ok=True)
    CREAM=hexrgb(C["cream"]);INK=hexrgb(C["ink"])
    w,h,mark=decode(OFF+"GRIMSTAC LOGO WITHOUT TEXT.png")
    markd=recolor_dark(mark,w,CREAM)
    tw,th,full=decode(OFF+"GRIMSTAC LOGO WITH TEXT.png");fulld=recolor_dark(full,tw,CREAM)
    # transparent logos, full size (README / marketing)
    encode("out/logo-mark-light.png",w,h,mark);encode("out/logo-mark-dark.png",w,h,markd)
    encode("out/logo-full-light.png",tw,th,full);encode("out/logo-full-dark.png",tw,th,fulld)
    # icon tiles: master 512, then downscale for the other sizes
    m_dark=composite(markd,w,h,INK,512,72);m_light=composite(mark,w,h,CREAM,512,72)
    def rgb2rgba(rows):return [bytearray(b for i in range(0,len(r),3) for b in (r[i],r[i+1],r[i+2],255)) for r in rows]
    M={"mark":rgb2rgba(m_dark),"mark-light":rgb2rgba(m_light)}
    if os.environ.get("GRIM_1024"):encode("out/mark-1024.png",1024,1024,rgb2rgba(composite(markd,w,h,INK,1024,144)))
    for name,rows in M.items():
        encode(f"out/{name}-512.png",512,512,rows)
        for z in (16,32,48,64,96,128,180,192,256):
            encode(f"out/{name}-{z}.png",z,z,resize(rows,512,512,z,z))
    # SVG tiles (embed the 512 PNG) + banner SVGs: official mark + block-letter product name
    import sys as _s; _s.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import vector_logo as VL
    for name,dark in (("mark",True),("mark-light",False)):
        sc=368/VL.VIEWBOX[2];tx=(512-VL.VIEWBOX[2]*sc)/2-VL.VIEWBOX[0]*sc;ty=(512-VL.VIEWBOX[3]*sc)/2-VL.VIEWBOX[1]*sc
        open(f"out/{name}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512"><rect width="512" height="512" fill="{C["ink"] if dark else C["cream"]}"/><g transform="translate({tx:.2f} {ty:.2f}) scale({sc:.5f})">{VL.mark_svg_inner(C["cream"] if dark else C["ink"])}</g></svg>\n')
    open("out/vector-mark-light.svg","w").write(VL.mark_svg());open("out/vector-mark-dark.svg","w").write(VL.mark_svg(ink=C["cream"]))
    def banner(dark,second,first="GRIM"):
        u=12;fg=C["cream"] if dark else C["ink"];sh=C["shadowDark"] if dark else C["sand"];ms=140
        mw=round(VL.VIEWBOX[2]*ms/VL.VIEWBOX[3]);sc=ms/VL.VIEWBOX[3]
        w1=len(word(first)[0])*u;w2=len(word(second)[0])*u;gap=u if second.startswith("-") else 2*u;x0=40+mw+36
        W=x0+w1+gap+w2+40;H=ms+80;y0=(H-6*u)//2
        mk=f'<g transform="translate({40-VL.VIEWBOX[0]*sc:.2f} {40-VL.VIEWBOX[1]*sc:.2f}) scale({sc:.5f})">{VL.mark_svg_inner(fg)}</g>'
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{mk}<g shape-rendering="crispEdges">'+wordmark(first,C["copper"],sh,u,x0,y0)+wordmark(second,fg,sh,u,x0+w1+gap,y0)+"</g></svg>\n"
    for nm,f,wd in (("","GRIM","-WORKS"),("-netctrl","NET","CTRL"),("-agents","GRIM","AGENTS")):
        for dk in (True,False):
            open(f"out/logo{nm}-{'dark' if dk else 'light'}.svg","w").write(banner(dk,wd,f))
    print(sorted(os.listdir("out")))


if __name__=="__main__":
    main()
