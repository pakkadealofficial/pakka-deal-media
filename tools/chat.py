import sys, json, asyncio, pathlib
N,T,TL,O,C='#0B2140','#267A6E','#5FC2B2','#F5AA49','#F7F5EF'
F="font-family:Helvetica,Arial,sans-serif"
def build(spec):
    SZ=spec.get('size',21)
    av=f'<div style="width:34px;height:34px;border-radius:17px;background:{spec["avatar"]};flex:none"></div>'
    def them(t): return f'<div style="display:flex;align-items:flex-end;gap:8px;align-self:flex-start">{av}<div style="max-width:300px;padding:12px 15px;border-radius:20px;background:#E4E6EB;color:#050505;font-size:{SZ}px;line-height:1.3;{F}">{t}</div></div>'
    def me(t): return f'<div style="align-self:flex-end;max-width:310px;padding:12px 15px;border-radius:20px;background:linear-gradient(180deg,#A033FF 0%,#0084FF 100%);background-attachment:fixed;color:#fff;font-size:{SZ}px;line-height:1.3;{F}">{t}</div>'
    stamp=lambda t: f'<div style="align-self:center;color:#65676B;font-size:15px;font-weight:600;letter-spacing:.3px;{F}">{t}</div>'
    def link(title,sub): return f'''<div style="display:flex;align-items:flex-end;gap:8px;align-self:{'flex-end' if spec.get('link_from_me') else 'flex-start'}">{'' if spec.get('link_from_me') else '<div style="width:34px"></div>'}<div style="width:300px;border-radius:18px;overflow:hidden;background:#E4E6EB">
<div style="height:{spec.get("lb",96)}px;background:{N};display:flex;align-items:center;justify-content:center"><img src="logo_dark.svg" style="width:{int(spec.get("lb",96)*1.15)}px"></div>
<div style="padding:10px 14px 12px;{F}"><p style="margin:0;font-size:19px;font-weight:700;color:#050505">{title}</p><p style="margin:3px 0 0;font-size:16px;color:#65676B">{sub}</p></div></div></div>'''
    body=''
    for m in spec['msgs']:
        k=m[0]
        if k=='photo':
            body+=f'<div id="photo" style="align-self:flex-end;width:{m[1]}px;height:{m[2]}px;border-radius:18px;background:#ccc"></div>'
        else:
            body+= them(m[1]) if k=='them' else me(m[1]) if k=='me' else stamp(m[1]) if k=='stamp' else link(m[1],m[2])
    body+=f'<div style="align-self:flex-end;width:16px;height:16px;border-radius:8px;background:{spec["avatar"]}"></div>'
    phone_icon='<svg width="30" height="30" viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.6 3.6a1 1 0 0 1-.25 1z" fill="#A033FF"/></svg>'
    bigav=av.replace('34px','42px').replace('17px','21px')
    phone=f'''<div style="position:absolute;left:596px;top:{spec.get("ptop",236)}px;width:456px;height:{spec.get("ph",880)}px;border-radius:60px;background:#111;padding:14px;box-sizing:border-box;box-shadow:0 30px 70px rgba(0,0,0,.5)">
<div style="width:100%;height:100%;border-radius:47px;overflow:hidden;background:#fff;display:flex;flex-direction:column">
<div style="padding:44px 18px 12px;display:flex;align-items:center;gap:12px;box-shadow:0 1px 0 #E4E6EB">
<svg width="22" height="22" viewBox="0 0 24 24"><path d="M15 4l-8 8 8 8" stroke="#A033FF" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div style="position:relative">{bigav}<span style="position:absolute;right:0;bottom:0;width:12px;height:12px;border-radius:6px;background:#31A24C;border:2px solid #fff"></span></div>
<div style="{F}"><p style="margin:0;font-size:20px;font-weight:700;color:#050505">{spec["contact"]}</p><p style="margin:0;font-size:15px;color:#65676B">Active now</p></div>
<div style="margin-left:auto">{phone_icon}</div></div>
<div style="flex:1;padding:14px 14px;display:flex;flex-direction:column;gap:9px">{body}</div></div></div>'''
    if spec.get('solid'):
        return f'''<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0}}*{{font-family:'DM Sans',sans-serif}}</style></head><body>
<div style="position:relative;width:1080px;height:1350px;overflow:hidden;background:{N}">
<div style="position:absolute;left:380px;top:120px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(38,122,110,.55),rgba(38,122,110,0) 65%)"></div>
<div style="position:absolute;left:-260px;top:900px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(245,170,73,.16),rgba(245,170,73,0) 65%)"></div>
<div style="position:absolute;left:20px;top:575px;transform:translateY(-50%) rotate(180deg);writing-mode:vertical-rl;font-size:20px;font-weight:600;letter-spacing:11px;color:rgba(247,245,239,.42);white-space:nowrap">SECURE PEER-TO-PEER DEALS</div>
<div style="position:absolute;left:72px;top:{spec.get("htop",360)}px;width:510px;color:{C}">
 <h1 style="margin:0;font-size:{spec.get("hs",64)}px;line-height:1.04;font-weight:800;letter-spacing:-1.4px">{spec["h1"] if spec.get("keepbr") else spec["h1"].replace("<br>"," ")} <span style="color:{O};display:{spec.get("h2disp","inline")}">{spec["h2"] if spec.get("keepbr") else spec["h2"].replace("<br>"," ")}</span></h1>
 <div style="width:70px;height:6px;border-radius:3px;background:{TL};margin:34px 0 28px"></div>
 <p style="margin:0;font-size:27px;line-height:1.3;font-weight:800;color:{TL}">Pakka Deal protection for any marketplace or chat deal.</p>
</div>
<div style="position:absolute;left:0;bottom:0;width:1080px;height:190px;background:{C}"></div><img src="lockup.png" style="position:absolute;left:52px;bottom:50px;width:480px">
<span style="position:absolute;right:52px;bottom:62px;padding:18px 32px;border-radius:40px;background:{O};color:{N};font-size:27px;font-weight:800">Coming soon on Android</span>
{phone}</div></body></html>'''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:transparent}}*{{font-family:'DM Sans',sans-serif}}</style></head><body>
<div style="position:relative;width:1080px;height:1350px">
<div style="position:absolute;left:0;top:0;width:1080px;height:200px;background:linear-gradient(rgba(11,33,64,.55),transparent)"></div>
<img src="logo_dark.svg" style="position:absolute;left:44px;top:34px;width:110px;filter:drop-shadow(0 2px 6px rgba(0,0,0,.4))">
<div style="position:absolute;left:0;top:840px;width:1080px;height:140px;background:linear-gradient(transparent,{N})"></div>
<div style="position:absolute;left:0;top:978px;width:1080px;height:372px;background:{N}"></div>
<div style="position:absolute;left:52px;top:880px;width:530px;color:{C}">
 <h1 style="margin:0;font-size:{spec.get("hs",54)}px;line-height:1.04;font-weight:800;letter-spacing:-1.2px">{spec["h1"]}<br><span style="color:{O}">{spec["h2"]}</span></h1>
 <p style="margin:18px 0 0;font-size:25px;line-height:1.3;font-weight:800;color:{TL}">Pakka Deal protection for any marketplace or chat deal.</p>
</div>
<span style="position:absolute;left:52px;bottom:48px;font-size:24px;font-weight:700;color:{TL}">Shake on it. It's Pakka.</span>
<span style="position:absolute;right:44px;bottom:34px;padding:18px 32px;border-radius:40px;background:{O};color:{N};font-size:27px;font-weight:800">Coming soon on Android</span>
{phone}</div></body></html>'''
async def render(name,spec={}):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1080,'height':1350})
        await pg.goto(pathlib.Path(name+'.html').resolve().as_uri()); await pg.evaluate('document.fonts.ready')
        r=await pg.evaluate("(()=>{const e=document.getElementById('photo');if(!e)return null;const b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height]})()")
        print('PHOTO',r)
        await pg.evaluate("(()=>{const e=document.getElementById('photo');if(e)e.style.background='transparent'})()")
        await pg.screenshot(path=name+'.png',omit_background=not spec.get('solid')); await b.close()
if __name__=='__main__':
    spec=json.load(open(sys.argv[1])); name=sys.argv[1].rsplit('.',1)[0]
    open(name+'.html','w').write(build(spec)); asyncio.run(render(name,spec))
