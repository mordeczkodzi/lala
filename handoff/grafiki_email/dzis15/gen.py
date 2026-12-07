import json,sys
FD='/tmp/claude-0/-home-user-lala/9af5c72f-959d-5981-b926-47b34d7272d6/scratchpad/fonts/'
def page(P,T,badge=True):
    css=''.join(f'<link rel="stylesheet" href="file://{FD}{p}">' for p in [
      'pop/package/400.css','pop/package/500.css','pop/package/600.css','pop/package/700.css',
      'fontsource-playfair-display-5.3.0/package/900.css','fontsource-playfair-display-5.3.0/package/900-italic.css',
      'fontsource-montserrat-5.3.0/package/800.css'])
    def el(i,inner,style):
        p=P[i]; return f'<div id="{i}" class="t" style="top:{p["top"]}px;font-size:{p["fs"]}px;letter-spacing:{p.get("ls",0)}px;transform:translateX({p.get("dx",0)+p.get("ls",0)/2}px);{style}">{inner}</div>'
    h=f'''<!doctype html><html><head><meta charset="utf-8">{css}<style>
    html,body{{margin:0;padding:0;background:transparent}}
    #wrap{{position:relative;width:1200px;height:2196px;overflow:hidden}}
    #bg{{position:absolute;left:0;top:0;width:1200px;height:2196px}}
    .t{{font-variant-numeric:lining-nums;font-feature-settings:"lnum" 1;position:absolute;left:0;width:1200px;text-align:center;white-space:nowrap;line-height:1}}
    .pf{{font-family:"Playfair Display";font-weight:900}}
    .pp{{font-family:"Poppins"}}
    .g{{display:inline-block;transform:skewX(-11deg);margin-right:.06em}}
    .g .d{{background:linear-gradient(180deg,#f2dca4,#d6b571);-webkit-background-clip:text;background-clip:text;color:transparent}}
    .mn{{display:inline-block;width:.36em;height:.085em;margin-right:.06em;vertical-align:.25em;border-radius:1px}}
    .g .mn{{background:linear-gradient(180deg,#f0d9a0,#dcbc7a)}}
    #badge .mn{{background:#fff8ee}}
    .pc{{color:#e2c483;-webkit-text-stroke:3px #e2c483}}
    .pcb{{-webkit-text-stroke:2px #fff8ee}}
    #badge{{position:absolute;left:{T["bx"]-T["br"]}px;top:{T["by"]-T["br"]}px;width:{2*T["br"]}px;height:{2*T["br"]}px;border-radius:50%;
      background:repeating-conic-gradient(from 0deg,#f6e2b8 0 5deg,#b3212e 5deg 10deg);box-shadow:0 10px 26px rgba(0,0,0,.35)}}
    #badge .in{{position:absolute;inset:9px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#be2633,#a91d2a 75%)}}
    #badge .tx{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(10deg);color:#fff8ee}}
    #badge .a{{font-family:"Poppins";font-weight:700;font-size:{T["bs"]}px;letter-spacing:2.6px;line-height:1}}
    #badge .b{{font-variant-numeric:lining-nums;font-feature-settings:"lnum" 1;font-family:"Playfair Display";font-weight:900;font-size:{T["bb"]}px;line-height:1;margin:6px 0 4px}}
    </style></head><body><div id="wrap"><img id="bg" src="clean.png">
    {el("strip",T["strip"],'font-family:Poppins;font-weight:600;color:#f7cfa6')}
    {el("l1",'<span class="g"><span class="mn"></span><span class="d">'+T["pct"].lstrip('−').rstrip('%')+'</span><span class="pc">%</span></span> na wszystko','font-family:PF;font-weight:900;color:#f6f3e5')}
    {el("l2",'tylko dziś','font-family:PF;font-weight:900;color:#f6f3e5')}
    {el("s1",T["s1"],'font-family:Poppins;font-weight:400;color:#e8f4e8')}
    {el("s2",T["s2"],'font-family:Poppins;font-weight:400;color:#e8f4e8')}
    {el("code",T["code"],'font-family:PF;font-weight:900;color:#7b1f2d')}
    {el("date",T["date"],'font-family:Poppins;font-weight:400;color:#c9eadb')}
    {'<div id="badge"><div class="in"></div><div class="tx"><div class="a">TYLKO DZIŚ</div><div class="b"><span class="mn"></span>'+T["pct"].lstrip('−').rstrip('%')+'<span class="pcb">%</span></div><div class="a">DO PÓŁNOCY</div></div></div>' if badge else ''}
    </div></body></html>'''
    return h.replace('font-family:PF;','font-family:&quot;Playfair Display&quot;;')
if __name__=='__main__':
    P=json.load(open(sys.argv[1])); T=json.load(open(sys.argv[2])); open(sys.argv[3],'w').write(page(P,T,badge=T.get('show_badge',True)))
