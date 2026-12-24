import json, re, sys
T = open('reel_guitar.html').read()

def bubble(m):
    k = m[0]; t = m[1]
    if k == 'stamp':
        return f'<div class="stamp it" data-t="{m[2]}">{t}</div>'
    if k == 'them':
        typ = ' data-typing="1"' if len(m) > 3 and m[3] else ''
        return f'<div class="them it" data-t="{m[2]}"{typ}><div class="av"></div><div class="m">{t}</div></div>'
    if k == 'me':
        return f'<div class="m me it" data-t="{m[2]}">{t}</div>'
    if k == 'link':
        side = 'flex-end' if m[4] else 'flex-start'
        return (f'<div class="link it" data-t="{m[3]}" style="align-self:{side}"><div class="b"><img src="logo_dark.svg" style="width:110px"></div>'
                f'<div class="t"><p style="font-size:24px;font-weight:700;color:#050505">{t}</p>'
                f'<p style="font-size:19px;color:#65676B;margin-top:4px">{m[2]}</p></div></div>')
    if k == 'video':
        # ['video', svg_file, duration, t]
        art = open(t).read()
        return (f'<div class="it" data-t="{m[3]}" style="align-self:flex-end;position:relative;width:200px;height:250px;border-radius:22px;overflow:hidden">{art}'
                f'<div style="position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:38px;background:rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center">'
                f'<svg width="34" height="34" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#fff"/></svg></div>'
                f'<span style="position:absolute;right:12px;bottom:12px;padding:3px 9px;border-radius:10px;background:rgba(0,0,0,.6);color:#fff;font:600 17px Helvetica,Arial,sans-serif">{m[2]}</span></div>')
    raise ValueError(k)

def build(spec):
    h = T
    h = re.sub(r'<div id="head">.*?</div>\n',
               f'<div id="head"><span id="h1">{spec["h1"]}</span><span id="h2" class="o">{spec["h2"]}</span></div>\n', h, count=1, flags=re.S)
    h = h.replace('>Rohan</p>', f'>{spec["contact"]}</p>')
    h = h.replace('linear-gradient(135deg,#7FA7D9,#3E5F8A)', spec['avatar'])
    inner = '\n  '.join(bubble(m) for m in spec['msgs'])
    h = re.sub(r'(<div id="inner">\n).*?(\n  <div class="them" id="typing">)', lambda mo: mo.group(1) + '  ' + inner + mo.group(2), h, count=1, flags=re.S)
    h = re.sub(r'<h2>.*?</h2>', f'<h2>{spec["end"]}</h2>', h, count=1, flags=re.S)
    if 'endsub' in spec:
        h = h.replace('<p class="sub">Pakka Deal protection for any marketplace or chat deal.</p>',
                      f'<p class="sub">{spec["endsub"]}<br>Pakka Deal protection for any marketplace or chat deal.</p>')
    a, b = spec['typing']
    h = h.replace('(t>=5.6&&t<6.6)', f'(t>={a}&&t<{b})')
    r = spec['h2t']
    h = h.replace("ease((t-4.9)/0.4); h2.style.opacity=t<4.9?0:p2", f"ease((t-{r})/0.4); h2.style.opacity=t<{r}?0:p2")
    if 'headsize' in spec:
        h = h.replace('font-size:74px;line-height:1.04', f'font-size:{spec["headsize"]}px;line-height:1.04')
    h = h.replace('<div id="body"><div id="inner">', '<div id="body"><div id="fade" style="position:absolute;left:0;right:0;top:0;height:70px;background:linear-gradient(#fff 15%,rgba(255,255,255,0));z-index:2;opacity:0"></div><div id="inner">')
    h = h.replace("inr.style.top=(over>0?-over:0)+'px';", "inr.style.top=(over>0?-over:0)+'px'; document.getElementById('fade').style.opacity=over>0?Math.min(1,over/40):0;")
    assert 'id="fade"' in h and "getElementById('fade')" in h
    # Brand assets from the boss: vertical "SECURE PEER-TO-PEER DEALS" rail and the full logo lockup on a cream end card
    RAIL = ('<div class="rail" style="position:absolute;right:34px;top:50%;transform:translateY(-50%) rotate(180deg);writing-mode:vertical-rl;'
            'font-size:24px;font-weight:600;letter-spacing:13px;color:{c};white-space:nowrap;z-index:3">SECURE PEER-TO-PEER DEALS</div>')
    h = h.replace('<div id="main">', '<div id="main" style="position:absolute;inset:0">' + RAIL.format(c='rgba(247,245,239,.42)'), 1)
    old_end = re.search(r'<div id="end">.*?\n</div>\n', h, flags=re.S).group(0)
    endh2 = spec["end"].replace('<span>', '<span style="color:#267A6E">')
    new_end = ('<div id="end" style="background:#F7F5EF;padding:0 130px">' + RAIL.format(c='#8A929C') +
               '\n <img src="lockup.png" style="width:820px">'
               f'\n <h2 style="color:#0B2140">{endh2}</h2>'
               '\n <p class="sub" style="color:#267A6E">Pakka Deal protection for any marketplace or chat deal.</p>'
               '\n <div class="cta">Coming soon on Android</div>\n</div>\n')
    h = h.replace(old_end, new_end)
    assert 'lockup.png' in h and h.count('SECURE PEER-TO-PEER DEALS') == 2
    return h

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); name = sys.argv[1].rsplit('.', 1)[0]
    out = build(spec)
    assert 'Rohan' not in out and 'guitar' not in out.lower(), 'template leftovers'
    open(name + '.html', 'w').write(out)
    print('wrote', name + '.html')
