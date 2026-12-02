import sys
from PIL import Image, ImageDraw, ImageFont
W,H,M=1080,1350,80
BG=(245,240,230); INK=(28,26,24); MUTED=(120,114,106); LINE=(222,214,200); CARD=(252,249,243)
COL={"yellow":(250,218,94),"green":(152,228,190),"blue":(170,208,245),"orange":(250,196,140)}
SERIF="/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
SANS="/usr/share/fonts/opentype/inter/Inter-Medium.otf"; SANSB="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
MONO="/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
EMO="/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
f=lambda p,s: ImageFont.truetype(p,s)

def wrap(d,text,fnt,maxw):
    out=[];cur=""
    for w in text.split():
        t=(cur+" "+w).strip()
        if d.textlength(t,font=fnt)<=maxw: cur=t
        else: out.append(cur); cur=w
    out.append(cur); return out

def strip_emoji(s): return "".join(ch for ch in s if ord(ch)<0x2000 or ch in "’‘“”…–—").strip()

def render(c,num,out):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    for x in range(40,W,40):
        for y in range(40,H,40): d.point((x,y),fill=(226,219,205))
    acc=COL[c["color"]]
    # header pill
    pf=f(MONO,24); lab=c["label"]; tw=d.textlength(lab,font=pf)
    d.rounded_rectangle([M,M,M+tw+36,M+46],radius=23,fill=INK); d.text((M+18,M+9),lab,font=pf,fill=BG)
    nf=f(MONO,24); nt=f"NOTA {num}"; d.text((W-M-d.textlength(nt,font=nf),M+10),nt,font=nf,fill=MUTED)
    # title
    size=104; tf=f(SERIF,size)
    lines=wrap(d,c["title"],tf,W-2*M)
    while len(lines)>4: size-=8; tf=f(SERIF,size); lines=wrap(d,c["title"],tf,W-2*M)
    y=M+120; lh=int(size*1.18)
    title=c["title"]; st=title.find(c.get("hl","")); en=st+len(c.get("hl",""))
    allw=title.split(" "); pos=0; mark=[]
    for w in allw:
        mark.append(st>=0 and pos>=st and pos+len(w)<=en); pos+=len(w)+1
    k=0
    for ln in lines:
        x=M; words=ln.split(" ")
        # highlight contiguous words that belong to hl phrase
        for i,w in enumerate(words):
            ww=d.textlength(w,font=tf); sp=d.textlength(" ",font=tf)
            if mark[k+i]:
                nxt = i+1<len(words) and mark[k+i+1]
                d.rectangle([x-4,y+size*0.42,x+ww+(sp if nxt else 0)+4,y+size*1.02],fill=acc)
            x+=ww+sp
        d.text((M,y),ln,font=tf,fill=INK); y+=lh; k+=len(words)
    y+=40
    t=c["type"]; data=c["data"]
    bf=f(SANS,40); bfb=f(SANSB,40)
    if t=="sub":
        d.rectangle([M,y,M+60,y+6],fill=INK); y+=50
        for ln in wrap(d,data,f(SANS,42),W-2*M-60):
            d.text((M,y),ln,font=f(SANS,42),fill=MUTED); y+=58
    elif t=="list":
        for i,item in enumerate(data):
            h=110; d.rounded_rectangle([M,y,W-M,y+h],radius=22,fill=CARD,outline=INK,width=3)
            cx=M+55; d.ellipse([cx-28,y+h/2-28,cx+28,y+h/2+28],fill=acc,outline=INK,width=2)
            nf2=f(MONO,28); s=str(i+1); d.text((cx-d.textlength(s,font=nf2)/2,y+h/2-18),s,font=nf2,fill=INK)
            d.text((M+110,y+h/2-25),item,font=bfb,fill=INK); y+=h+22
    elif t=="poll":
        for i,item in enumerate(data):
            h=104; d.rounded_rectangle([M,y,W-M,y+h],radius=52,fill=CARD,outline=INK,width=3)
            cx=M+52; d.ellipse([cx-28,y+h/2-28,cx+28,y+h/2+28],fill=acc,outline=INK,width=2)
            nf2=f(MONO,28); s="ABCD"[i]; d.text((cx-d.textlength(s,font=nf2)/2,y+h/2-18),s,font=nf2,fill=INK)
            d.text((M+105,y+h/2-25),item,font=bfb,fill=INK); y+=h+20
    elif t=="ba":
        for i,(lab2,txt) in enumerate((("× SEBELUM",data[0]),("✓ LEPAS",data[1]))):
            lines2=wrap(d,txt,bfb,W-2*M-70); h=80+len(lines2)*54
            d.rounded_rectangle([M,y,W-M,y+h],radius=22,fill=CARD if i==0 else acc,outline=INK,width=3)
            d.text((M+35,y+24),lab2,font=f(MONO,24),fill=MUTED if i==0 else INK)
            yy=y+62
            for ln in lines2:
                d.text((M+35,yy),ln,font=bfb,fill=MUTED if i==0 else INK)
                if i==0:
                    lw=d.textlength(ln,font=bfb); d.line([M+35,yy+26,M+35+lw,yy+26],fill=MUTED,width=3)
                yy+=54
            y+=h+26
    elif t=="chat":
        for who,txt in data:
            txt=strip_emoji(txt) or "..."
            me=who=="AKU"; lines2=wrap(d,txt,f(SANS,38),620); h=40+len(lines2)*50
            bw=max(d.textlength(l,font=f(SANS,38)) for l in lines2)+60
            lf=f(MONO,20)
            x0 = W-M-bw if me else M
            d.text((W-M-d.textlength(who,font=lf) if me else M+10,y),who,font=lf,fill=MUTED); y+=30
            d.rounded_rectangle([x0,y,x0+bw,y+h],radius=22,fill=acc if me else CARD,outline=INK,width=3)
            yy=y+20
            for ln in lines2: d.text((x0+30,yy),ln,font=f(SANS,38),fill=INK); yy+=50
            y+=h+18
    # footer
    fy=H-M-70; d.line([M,fy,W-M,fy],fill=LINE,width=3)
    d.ellipse([M,fy+38,M+26,fy+64],fill=acc,outline=INK,width=2)
    d.text((M+42,fy+32),c["foot"],font=f(SANSB,34),fill=INK)
    af=f(SANSB,40); d.text((W-M-30,fy+28),"→",font=af,fill=INK)
    if y>fy-20: print("OVERFLOW",num,y,fy,file=sys.stderr)
    im.save(out,quality=90)
