"""Derive the syntax palette: Catalina system colors adjusted to 4.5:1, and the role assignment
closest to Xcode 11 that keeps roles apart. Run: python3 tools/palette.py
"""
import itertools, math
def rgb(h): h=h.lstrip("#"); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def hx(c): return "#%02X%02X%02X"%tuple(max(0,min(255,round(x*255))) for x in c)
def lin(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def delin(c): return 12.92*c if c<=0.0031308 else 1.055*c**(1/2.4)-0.055
def lum(h): r,g,b=map(lin,rgb(h)); return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b):
    x,y=sorted((lum(a),lum(b)),reverse=True); return (x+0.05)/(y+0.05)
def to_oklab(h):
    r,g,b=map(lin,rgb(h))
    l=0.4122214708*r+0.5363325363*g+0.0514459929*b; m=0.2119034982*r+0.6806995451*g+0.1073969566*b; s=0.0883024619*r+0.2817188376*g+0.6299787005*b
    l,m,s=[x**(1/3) for x in (l,m,s)]
    return (0.2104542553*l+0.7936177850*m-0.0040720468*s, 1.9779984951*l-2.4285922050*m+0.4505937099*s, 0.0259040371*l+0.7827717662*m-0.8086757660*s)
def from_oklab(L,a,b):
    l=(L+0.3963377774*a+0.2158037573*b)**3; m=(L-0.1055613458*a-0.0638541728*b)**3; s=(L-0.0894841775*a-1.2914855480*b)**3
    r=4.0767416621*l-3.3077115913*m+0.2309699292*s; g=-1.2684380046*l+2.6097574011*m-0.3413193965*s; bb=-0.0041960863*l-0.7034186147*m+1.7076146010*s
    return tuple(delin(max(0,min(1,x))) for x in (r,g,bb))
def lch(h): L,a,b=to_oklab(h); return L, math.hypot(a,b), math.degrees(math.atan2(b,a))%360
def from_lch(L,C,H):
    # reduce chroma until in gamut
    while C>0:
        a,b=C*math.cos(math.radians(H)),C*math.sin(math.radians(H))
        l=(L+0.3963377774*a+0.2158037573*b)**3; m=(L-0.1055613458*a-0.0638541728*b)**3; s=(L-0.0894841775*a-1.2914855480*b)**3
        r=4.0767416621*l-3.3077115913*m+0.2309699292*s; g=-1.2684380046*l+2.6097574011*m-0.3413193965*s; bb=-0.0041960863*l-0.7034186147*m+1.7076146010*s
        if all(-1e-4<=x<=1+1e-4 for x in (r,g,bb)): return hx(tuple(delin(max(0,min(1,x))) for x in (r,g,bb)))
        C-=0.002
    return hx(from_oklab(L,0,0))
def dE(a,b): A,B=to_oklab(a),to_oklab(b); return math.dist(A,B)
def adjust(h,bg,target=4.5):
    if cr(h,bg)>=target: return h
    L,C,H=lch(h); dark_bg=lum(bg)<0.2
    while True:
        L+= 0.002 if dark_bg else -0.002
        c=from_lch(L,C,H)
        if cr(c,bg)>=target: return c
BG={"light":"#FFFFFF","dark":"#1E1E1E"}
CAT={"red":("#FF3B30","#FF453A"),"orange":("#FF9500","#FF9F0A"),"yellow":("#FFCC00","#FFD60A"),"green":("#28CD41","#32D74B"),"teal":("#5AC8FA","#64D2FF"),"blue":("#007AFF","#0A84FF"),"indigo":("#5856D6","#5E5CE6"),"purple":("#AF52DE","#BF5AF2"),"pink":("#FF2D55","#FF375F"),"brown":("#A2845E","#AC8E68")}
XC={"keyword":("#AD3DA4","#FF7AB2"),"string":("#D12F1B","#FF8170"),"number":("#272AD8","#D9C97C"),"attribute":("#78492A","#FFA14F"),"declaration":("#0F68A0","#4EB0CC"),"project":("#3E8087","#78C2B3"),"system":("#804FB8","#B281EB")}
ADJ={k:(adjust(v[0],BG["light"]),adjust(v[1],BG["dark"])) for k,v in CAT.items()}
XADJ={k:(adjust(v[0],BG["light"]),adjust(v[1],BG["dark"])) for k,v in XC.items()}
if __name__=="__main__":
    print("Catalina adjusted to 4.5:1 (light | dark):")
    for k,(l,d) in ADJ.items(): print(f"  {k:7} {CAT[k][0]}->{l} {cr(l,BG['light']):.2f} | {CAT[k][1]}->{d} {cr(d,BG['dark']):.2f}")
    roles=list(XC); cols=list(CAT)
    def minpair(assign,t):
        vals=[ADJ[c][t] for c in assign]; return min(dE(a,b) for a,b in itertools.combinations(vals,2))
    xmin=[min(dE(XADJ[a][t],XADJ[b][t]) for a,b in itertools.combinations(roles,2)) for t in (0,1)]
    print("Xcode 11 own min pairwise dE (light, dark):",[round(x,3) for x in xmin])
    cost={(r,c):dE(ADJ[c][0],XADJ[r][0])+dE(ADJ[c][1],XADJ[r][1]) for r in roles for c in cols}
    res=[]
    for perm in itertools.permutations(cols,len(roles)):
        mp=min(minpair(perm,0),minpair(perm,1))
        res.append((sum(cost[(r,c)] for r,c in zip(roles,perm)),mp,perm))
    for thr in (0.06,0.07,0.0795):
        ok=sorted([x for x in res if x[1]>=thr])[:3]
        print(f"\nbest with min pairwise dE >= {thr}:")
        for s,mp,perm in ok: print(f"  cost {s:.3f} minpair {mp:.3f}  "+", ".join(f"{r}={c}" for r,c in zip(roles,perm)))
