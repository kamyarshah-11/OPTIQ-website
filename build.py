from pathlib import Path
import re, html, math
root=Path(__file__).parent
raw=(root/'prompt.txt').read_text(encoding='utf-8-sig')
raw=re.sub(r'^Alireza Amini, \[.*?\]\s*$', '',raw,flags=re.M)
parts=re.split(r'^OPTIQ WEBSITE — SECTION 0[2-5]\s*$',raw,flags=re.M)
def after(s,label):
    return next(x.strip() for x in s.split(label,1)[1].lstrip(':').splitlines() if x.strip())
def e(s): return html.escape(s)
def p(s): return '<p>'+e(s)+'</p>'
def icon(n):
    paths=[
    '<rect x="17" y="5" width="14" height="10" rx="2"/><path d="M24 15v8M8 30v-7h32v7"/><rect x="2" y="30" width="12" height="10" rx="2"/><rect x="18" y="30" width="12" height="10" rx="2"/><rect x="34" y="30" width="12" height="10" rx="2"/>',
    '<path d="M7 10h13m-13 12h13M7 34h13m6-24 13 12-13 12M39 22h5"/><circle cx="7" cy="10" r="3"/><circle cx="7" cy="22" r="3"/><circle cx="7" cy="34" r="3"/>',
    '<path d="m24 3 18 10v21L24 45 6 34V13Z M24 10l12 7v14l-12 7-12-7V17Z"/><circle cx="24" cy="24" r="5"/>',
    '<path d="M6 24h14m0 0 12-13h10m-22 13 12 13h10"/><circle cx="6" cy="24" r="4"/><circle cx="41" cy="11" r="4"/><circle cx="41" cy="37" r="4"/>',
    '<circle cx="24" cy="14" r="8"/><path d="M8 42v-4a16 16 0 0 1 32 0v4"/>',
    '<path d="M5 38h38M10 32V21m10 11V12m10 20V17m10 15V6"/>',
    '<path d="M5 36l10-12 9 5 9-16 10-7M33 6h10v10"/>',
    '<path d="M5 24h12l9-13h16M17 24l9 13h16"/><circle cx="5" cy="24" r="3"/><circle cx="42" cy="11" r="3"/><circle cx="42" cy="37" r="3"/>']
    return '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+paths[n%len(paths)]+'</svg>'
def network():
    out=['<svg class="network" viewBox="0 0 520 520" role="img" aria-label="شبکه مفهومی هوشمندی عملیاتی OPTIQ"><defs><radialGradient id="halo"><stop stop-color="#2A8796" stop-opacity=".32"/><stop offset="1" stop-color="#081F2C" stop-opacity="0"/></radialGradient></defs><circle cx="260" cy="260" r="258" fill="url(#halo)"/>']
    for r in [55,88,122,158,195,230]:
        out.append(f'<circle cx="260" cy="260" r="{r}" fill="none" stroke="#2A8796" stroke-opacity=".38" stroke-width="1" stroke-dasharray="3 7"/>')
    for j in range(4):
        pts=[]
        for i in range(12):
            a=2*math.pi*i/12+j*.19
            r=90+j*43+9*math.sin(i*2.4+j)
            pts.append((260+r*math.cos(a),260+r*math.sin(a)))
        for i,(x,y) in enumerate(pts):
            xx,yy=pts[(i+1)%12]
            out.append(f'<path d="M{x:.1f} {y:.1f}L{xx:.1f} {yy:.1f}" stroke="#2A8796" stroke-opacity=".65" fill="none"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{4 if i%3==0 else 2.5}" fill="{ "#F77127" if i%7==0 else "#2A8796"}"/>')
            if j: out.append(f'<path d="M260 260L{x:.1f} {y:.1f}" stroke="#115269" stroke-opacity=".55"/>')
    out.append('<path d="M260 203l50 29v56l-50 29-50-29v-56z" fill="#115269" stroke="#2A8796" stroke-width="2"/><text x="260" y="269" text-anchor="middle" fill="#F8F0DB" font-family="Arial,sans-serif" font-weight="700" font-size="24">OPTIQ</text></svg>')
    return ''.join(out)
h=parts[0].split('4. HERO SECTION CONTENT',1)[1]
hero=f'''<section class="hero" id="home"><div class="hero-copy" dir="rtl"><div class="eyebrow" dir="ltr"><i></i> INDUSTRIAL INTELLIGENCE</div><h1>{e(after(h,'Main Headline'))}</h1><h2 class="product"><bdi>OPTIQ</bdi><span>{e(after(h,'Product Description'))}</span></h2>{p(after(h,'Main Paragraph'))}{p(after(h,'Secondary Paragraph'))}<div class="actions"><a class="primary" href="#intelligence">{e(after(h,'Primary CTA'))} <span aria-hidden="true">←</span></a><a class="secondary" href="#meeting" data-meeting>{e(after(h,'Secondary CTA'))}</a></div></div><div class="hero-art" dir="ltr">{network()}<div class="slogan">{e(after(h,'Brand Slogan'))}</div></div></section>'''
s=parts[1]
paras=[after(s,'Paragraph 0'+str(i)) for i in range(1,8)]
sec2=f'<section id="intelligence" class="section" dir="rtl"><div class="section-head"><span class="index" dir="ltr">02 / INTELLIGENCE</span><h2>{e(after(s,"Persian Title"))}</h2></div><div class="split"><div>{p(paras[0])}{p(paras[1])}{p(paras[2])}</div><div class="flow" dir="ltr"><div class="flow-input">'+''.join(f'<div class="node">{icon(i)}<span>{label}</span></div>' for i,label in enumerate(['Human Resources','Industrial Equipment','Production Capacity','Orders','Energy Consumption','Organizational Processes']))+'</div><div class="core">OPTIQ</div><div class="flow-output"><i></i><i></i><i></i><small>Decision intelligence</small></div></div></div><div class="reading">'+''.join(p(x) for x in paras[3:])+'</div></section>'
s=parts[2]
titles=[after(s,f'Challenge {i:02}').splitlines()[0] for i in []]
ch=re.split(r'Challenge 0[1-6]\s*\n',s)[1:7]
cards=[]
for i,c in enumerate(ch):
    cards.append(f'<article class="card"><div class="card-top">{icon(i)}<span class="number">0{i+1}</span></div><h3>{e(after(c,"Title:"))}</h3>{p(after(c,"Description:"))}</article>')
sec3=f'<section class="section" dir="rtl" id="challenges"><div class="section-head"><span class="index" dir="ltr">03 / CHALLENGES</span><h2>{e(after(s,"Main Heading"))}</h2></div><div class="intro">'+p(after(s,'Introduction — Paragraph 01'))+p(after(s,'Paragraph 02'))+p(after(s,'Paragraph 03'))+f'</div><h3>{e(after(s,"Challenges Heading"))}</h3><div class="challenge-grid">'+''.join(cards)+f'</div><div class="statement"><h3>{e(after(s,"Final Statement")).replace("تصمیم درست","<strong>تصمیم درست</strong>")}</h3>{p(after(s,"Closing Text"))}</div></section>'
s=parts[3]
steps=re.split(r'STEP 0[1-4]\s*\n',s)[1:5]
stepcards=[]
for i,c in enumerate(steps):
    stepcards.append(f'<article class="card step"><div class="card-top">{icon(i)}<span class="number">0{i+1}</span></div><h3>{e(after(c,"Persian Title:"))}</h3><span class="english" dir="ltr">{e(after(c,"English Title:"))}</span>{p(after(c,"Description:"))}</article>')
sec4=f'<section class="section" dir="rtl" id="method"><div class="section-head"><span class="index" dir="ltr">04 / METHODOLOGY</span><h2>{e(after(s,"Main Heading"))}</h2></div><div class="intro">{p(after(s,"Introduction — Paragraph 01"))}{p(after(s,"Paragraph 02"))}</div><h3>{e(after(s,"Process Heading"))}</h3><div class="steps">'+''.join(stepcards)+f'</div><div class="statement"><h3>{e(after(s,"Final Statement"))}</h3></div></section>'
s=parts[4]
caps=re.split(r'CAPABILITY 0[1-8]\s*\n',s)[1:9]
capcards=[]
for i,c in enumerate(caps):
    features=c.split('Features:',1)[1].split('⸻',1)[0]
    bullets=re.findall(r'^• (.+)$',features,re.M)
    capcards.append(f'<article class="card capability"><div class="card-top">{icon([0,1,2,3,6,4,5,7][i])}<span class="number">0{i+1}</span></div><h3>{e(after(c,"Persian Title:"))}</h3><span class="english" dir="ltr">{e(after(c,"English Title:"))}</span>{p(after(c,"Description:"))}<ul>'+''.join('<li>'+e(x)+'</li>' for x in bullets)+'</ul></article>')
sec5='<section class="section" dir="rtl" id="capabilities"><div class="section-head"><span class="index" dir="ltr">05 / CAPABILITIES</span><h2>قابلیت‌های هوشمند <bdi>OPTIQ</bdi></h2></div><div class="cap-grid">'+''.join(capcards)+'</div></section>'
doc='''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#081F2C"><title>OPTIQ | هوشمندی صنعتی</title><link rel="stylesheet" href="styles.css"><script src="app.js" defer></script></head><body><header class="site-header"><a class="wordmark" href="#home" dir="ltr" aria-label="OPTIQ Home">OPTIQ<span> / </span></a><nav aria-label="ناوبری اصلی"><a href="#intelligence">درباره OPTIQ</a><a href="#method">رویکرد</a><a href="#capabilities">قابلیت‌ها</a></nav></header><main>'''+hero+sec2+sec3+sec4+sec5+'''</main><dialog id="meeting" dir="rtl"><form id="meeting-form"><h2>درخواست جلسه معرفی</h2><label>نام شما<input name="name" required autocomplete="name"></label><label>توضیحات<textarea name="message" rows="4" required></textarea></label><p>درخواست در برنامه ایمیل شما آماده می‌شود. گیرنده را در برنامه ایمیل انتخاب کنید.</p><div class="actions"><button class="primary" type="submit">آماده‌سازی ایمیل</button><button class="secondary" type="button" data-close>بستن</button></div></form></dialog><footer><a class="wordmark" href="#home" dir="ltr">OPTIQ</a><a href="#home">بازگشت به بالا ↑</a></footer></body></html>'''




doc=doc.replace('><', '>\n<')
(root/'index.html').write_text(doc,encoding='utf-8')
