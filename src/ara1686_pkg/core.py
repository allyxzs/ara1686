
import math
def compute(kind,x,y,z):
    if kind=="carbon":
        p=[x*12*0.42,y*12*0.19,z*250]; return sum(p),p
    if kind=="aqi":
        a=x*50/12 if x<=12 else 50+(x-12)*50/23.4 if x<=35.4 else 100+(x-35.4)*2
        b=y*50/54 if y<=54 else 50+(y-54)*0.5
        c=z*50/54 if z<=54 else 50+(z-54)
        p=[a,b,c]; return max(p),p
    if kind=="color":
        x,y,z=[min(255,max(0,v)) for v in (x,y,z)]; p=[0.2126*x,0.7152*y,0.0722*z]; return sum(p),p
    if kind=="laser":
        ph=1240/max(x,1); loss=0.2*z; out=y*10**(-loss/10); return out,[ph,loss,out]
    if kind=="quantum":
        fr=x*z/max(y,0.001); return fr,[fr,1240/max(x,1),x/1000]
    if kind=="relativity":
        b=min(max(x,0),0.999); g=1/math.sqrt(1-b*b); return g,[g,y*g,z/g]
    if kind=="particle":
        return x/1000,[x/1000,x*1.78266192e-30,1239.84/max(x,0.001)]
    if kind=="decay":
        f=0.5**(z/max(y,0.001)); return x*f,[x*f,x-x*f,f*100]
    if kind=="energy":
        eff=y/100; fi=x*8.2e13*eff/3.6e15; fu=x*3.4e14*eff/3.6e15
        return fu,[fi,fu,fu*1000/max(z,1)]
    return x-y,[x-y,y/max(x,0.001)*100,y/max(z-y,1)]
def grafico_svg(name,color,kind,defs):
    v,p=compute(kind,*defs); mx=max([abs(q) for q in p]+[1e-9])
    bars=""
    for i,q in enumerate(p):
        w=abs(q)/mx*420
        bars+=f'<rect x="150" y="{70+i*56}" width="{w:.1f}" height="30" rx="9" fill="{color}"/><text x="20" y="{92+i*56}" font-size="20" fill="#eef2ff">{"ABC"[i]}</text><text x="{162+w:.1f}" y="{92+i*56}" font-size="18" fill="#aeb9d4">{q:.4g}</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="280" viewBox="0 0 760 280"><rect width="760" height="280" rx="24" fill="#070b16"/><text x="20" y="42" font-size="26" font-weight="700" fill="#eef2ff">{name}</text>{bars}</svg>\n'
