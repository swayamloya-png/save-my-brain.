import os
D=os.path.dirname(os.path.abspath(__file__))
FONTS='<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500&family=IBM+Plex+Serif:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Public+Sans:wght@400;500;600&display=swap" rel="stylesheet">'
CSS='''
:root{--g:#032d21;--g2:#0b3b2d;--c:#f3f0ea;--c2:#e9e4d8;--y:#f2c14e;--ink:#10201a;--mut:#4f5f57;--sage:#b9cbbf}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:2000px;height:2000px;background:var(--c)}
.k{width:2000px;height:2000px;position:relative;overflow:hidden;font-family:'Public Sans',sans-serif;color:var(--ink)}
.serif{font-family:'IBM Plex Serif',Georgia,serif}
.mono{font-family:'IBM Plex Mono',monospace;letter-spacing:.08em;text-transform:uppercase;font-weight:500}
.ph{position:absolute;background-size:cover;background-repeat:no-repeat}
.brand{font-family:'IBM Plex Serif',serif;font-weight:600;font-size:46px;letter-spacing:-.01em}
.grain{position:absolute;inset:0;pointer-events:none;opacity:.07;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
'''
def page(name, body, extra=''):
    html=f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}{extra}</style></head><body><div class="k">{body}</div></body></html>'
    open(os.path.join(D,'html',name+'.html'),'w').write(html)
os.makedirs(os.path.join(D,'html'),exist_ok=True)
P=lambda f:f'../prep/{f}'

# 01 packshot: clean, no text (Google Shopping / Meta catalog safe)
page('01_packshot', f'<div class="ph" style="inset:0;background-image:url({P("p01.jpg")})"></div>')

# 02A: problem + three jobs, Annie smiling with the kit
jobs='''
<div class="jobs">
 <div><p class="mono lab">Today · ~1 hour</p><p class="serif jt">Calm, steady focus</p><p class="js">Natural caffeine + L-theanine</p></div>
 <div><p class="mono lab">Weeks 4 to 12</p><p class="serif jt">A sharper memory, slowly</p><p class="js">300 mg BacoMind® brahmi</p></div>
 <div><p class="mono lab">Every day</p><p class="serif jt">Brain nutrition</p><p class="js">Vitamins B6, B9 and B12</p></div>
</div>'''
page('02A_three_jobs', f'''
<div class="ph" style="left:0;top:0;width:2000px;height:1060px;background-image:url({P("p21.jpg")});background-position:50% 4%"></div>
<div style="position:absolute;left:0;top:1060px;width:2000px;height:940px;background:var(--g);color:var(--c);padding:90px 110px">
 <p class="mono" style="font-size:42px;color:var(--y)">Dr. Annie Jain · founder</p>
 <p class="serif" style="font-size:104px;line-height:1.06;font-weight:500;margin-top:26px;letter-spacing:-.015em">Screens and too little sleep gave me brain&nbsp;fog.</p>
 <p class="serif" style="font-size:66px;font-style:italic;color:var(--sage);margin-top:22px">So I made one capsule that does three jobs.</p>
 {jobs}
</div>''', '''.jobs{display:grid;grid-template-columns:repeat(3,1fr);gap:56px;margin-top:62px;border-top:2px solid rgba(243,240,234,.22);padding-top:44px}
.lab{font-size:38px;color:var(--y)}.jt{font-size:60px;line-height:1.08;margin-top:14px;font-weight:500}.js{font-size:40px;color:var(--sage);margin-top:14px;line-height:1.25}''')

# 02B: same story, Annie with jar over the eye, split layout
page('02B_three_jobs', f'''
<div class="ph" style="left:0;top:0;width:1000px;height:2000px;background-image:url({P("p22.jpg")});background-position:58% 40%"></div>
<div style="position:absolute;left:1000px;top:0;width:1000px;height:2000px;background:var(--g);color:var(--c);padding:120px 96px">
 <p class="mono" style="font-size:40px;color:var(--y)">Dr. Annie Jain · founder</p>
 <p class="serif" style="font-size:96px;line-height:1.07;font-weight:500;margin-top:34px;letter-spacing:-.015em">Screens and too little sleep gave me brain&nbsp;fog.</p>
 <p class="serif" style="font-size:62px;line-height:1.18;font-style:italic;color:var(--sage);margin-top:34px">So I made one capsule that does three jobs.</p>
 <div class="rows">
  <div><p class="mono lab">Today · ~1 hour</p><p class="serif jt">Calm, steady focus</p><p class="js">Natural caffeine + L-theanine</p></div>
  <div><p class="mono lab">Weeks 4 to 12</p><p class="serif jt">A sharper memory, slowly</p><p class="js">300 mg BacoMind® brahmi</p></div>
  <div><p class="mono lab">Every day</p><p class="serif jt">Brain nutrition</p><p class="js">Vitamins B6, B9 and B12</p></div>
 </div>
 <p class="brand" style="position:absolute;left:96px;bottom:96px;color:var(--sage)">focus. <span style="font-weight:400">by save my brain.</span></p>
</div>''', '''.rows{margin-top:80px}.rows>div{border-top:2px solid rgba(243,240,234,.22);padding:46px 0 42px}
.lab{font-size:40px;color:var(--y)}.jt{font-size:68px;line-height:1.1;margin-top:12px;font-weight:500}.js{font-size:44px;color:var(--sage);margin-top:10px}''')

# 03A: timeline, capsules photo right
steps=[('Day 1','Calm, switched&#8209;on focus within about an hour.'),('Week 1','Long work blocks start to feel easier.'),('Week 4','Afternoons feel less foggy.'),('Week 12','The full BacoMind® course. Memory and recall build here.')]
tl=''.join(f'<div class="st"><span class="dot"></span><p class="mono sl">{a}</p><p class="serif sx">{b}</p></div>' for a,b in steps)
page('03A_timeline', f'''
<div style="position:absolute;left:0;top:0;width:1060px;height:2000px;background:var(--g);color:var(--c);padding:120px 100px 100px 110px">
 <p class="mono" style="font-size:40px;color:var(--y)">What to expect</p>
 <p class="serif" style="font-size:108px;line-height:1.04;font-weight:500;margin-top:30px;letter-spacing:-.015em">Honestly,<br>week by week.</p>
 <div class="tl">{tl}</div>
 <p style="position:absolute;left:110px;right:90px;bottom:100px;font-size:38px;line-height:1.35;color:var(--sage)">Brahmi works slowly, so I'd give it the full 12 weeks. Everyone's different.</p>
</div>
<div class="ph" style="left:1060px;top:0;width:940px;height:2000px;background-image:url({P("p38.jpg")});background-position:30% 50%"></div>''',
'''.tl{margin-top:84px;position:relative;padding-left:70px}.tl:before{content:"";position:absolute;left:14px;top:22px;bottom:60px;width:3px;background:rgba(243,240,234,.28)}
.st{position:relative;margin-bottom:62px}.dot{position:absolute;left:-70px;top:12px;width:32px;height:32px;border-radius:50%;background:var(--y)}
.sl{font-size:44px;color:var(--y)}.sx{font-size:60px;line-height:1.16;margin-top:10px}''')

# 03B: timeline, cream, horizontal steps, Annie thinking with jar
hz=''.join(f'<div class="h"><p class="mono hl">{a}</p><div class="bar"></div><p class="serif hx">{b}</p></div>' for a,b in steps)
page('03B_timeline', f'''
<div class="ph" style="left:0;top:0;width:2000px;height:1080px;background-image:url({P("p30.jpg")});background-position:50% 30%"></div>
<div style="position:absolute;left:0;top:1080px;width:2000px;height:920px;background:var(--c);padding:80px 100px">
 <p class="serif" style="font-size:96px;font-weight:500;color:var(--g);letter-spacing:-.015em">What to expect, honestly.</p>
 <div class="hz">{hz}</div>
 <p style="font-size:38px;color:var(--mut);margin-top:46px">Brahmi works slowly, so I'd give it the full 12 weeks. Everyone's different. <span class="serif" style="font-style:italic;color:var(--g)">Dr. Annie</span></p>
</div>''', '''.hz{display:grid;grid-template-columns:repeat(4,1fr);gap:40px;margin-top:56px}
.hl{font-size:42px;color:var(--g)}.bar{height:8px;border-radius:4px;background:var(--g);margin:20px 0 26px}
.h:nth-child(1) .bar{opacity:.35}.h:nth-child(2) .bar{opacity:.55}.h:nth-child(3) .bar{opacity:.75}
.hx{font-size:52px;line-height:1.16;color:var(--ink)}''')

# 04: ingredients on the real flat lay
card=lambda x,y,w,a,b: f'<div class="cd" style="left:{x}px;top:{y}px;width:{w}px"><p class="serif ca">{a}</p><p class="cb">{b}</p></div>'
page('04_ingredients', f'''
<div class="ph" style="inset:0;background-image:url({P("p37.jpg")})"></div>
<div class="cd hd" style="left:50px;top:50px;width:660px"><p class="mono" style="font-size:38px;color:var(--g)">Every dose</p>
<p class="serif" style="font-size:84px;line-height:1.05;font-weight:500;color:var(--g);margin-top:14px;letter-spacing:-.015em">What's inside, and why it's there.</p></div>
{card(70,1200,640,'300 mg BacoMind® brahmi','Standardised brahmi, the dose used in 12-week studies on memory.')}
{card(1330,830,610,'40 mg natural caffeine','From coffee beans. Less than half a cup.')}
{card(830,1470,560,'80 mg L&#8209;theanine','From tea. Smooths out the caffeine, so you stay calm.')}
{card(1330,1150,610,'B6 · B9 · B12','Everyday brain nutrition.')}
''', '''.cd{position:absolute;background:rgba(243,240,234,.94);border-radius:30px;padding:34px 40px;box-shadow:0 10px 40px rgba(3,45,33,.12)}
.ca{font-size:52px;font-weight:600;color:var(--g);line-height:1.1}.cb{font-size:38px;line-height:1.3;color:var(--ink);margin-top:10px}
.hd{background:rgba(243,240,234,.9)}''')

# 05: trust, lab shot
ticks=['Made in a WHO-GMP certified facility','FSSAI licensed','Lab-tested: heavy metals, assay, microbial','Every dose on the label, no proprietary blends','100% vegetarian capsule']
tk=''.join(f'<div class="tk"><span class="ic">✓</span><span>{t}</span></div>' for t in ticks)
page('05_trust', f'''
<div class="ph" style="left:0;top:0;width:1040px;height:2000px;background-image:url({P("p32.jpg")});background-position:42% 50%"></div>
<div style="position:absolute;left:1040px;top:0;width:960px;height:2000px;background:var(--g);color:var(--c);padding:120px 90px">
 <p class="serif" style="font-size:100px;line-height:1.04;font-weight:500;letter-spacing:-.015em">I'm a doctor first.</p>
 <p class="serif" style="font-size:64px;line-height:1.2;font-style:italic;color:var(--sage);margin-top:30px">If I can't show you the study, it doesn't go in the capsule.</p>
 <p class="mono" style="font-size:38px;color:var(--y);margin-top:36px">Dr. Annie Jain · founder</p>
 <div style="margin-top:74px">{tk}</div>
 <p style="position:absolute;left:90px;right:80px;bottom:100px;font-size:36px;line-height:1.35;color:var(--sage)">Formulated with Dr. Shuchi Arora and our team of doctors and scientists.</p>
</div>''', '''.tk{display:flex;gap:30px;align-items:flex-start;font-size:50px;line-height:1.25;padding:34px 0;border-top:2px solid rgba(243,240,234,.16)}
.ic{flex:none;width:56px;height:56px;border-radius:50%;background:var(--y);color:var(--g);display:grid;place-items:center;font-size:34px;font-weight:700;margin-top:-2px}''')

# 06A: ritual, box with founder note
page('06A_ritual', f'''
<div style="position:absolute;left:0;top:0;width:1000px;height:2000px;background:var(--c);padding:130px 90px 100px 110px">
 <p class="mono" style="font-size:40px;color:var(--g)">How I take it</p>
 <p class="serif" style="font-size:104px;line-height:1.04;font-weight:500;color:var(--g);margin-top:30px;letter-spacing:-.015em">The box has a second job.</p>
 <div class="rs">
  <div><p class="serif n">1</p><p class="t">One capsule after breakfast. Before 2 p.m.</p></div>
  <div><p class="serif n">2</p><p class="t">Phone goes face-down in the box.</p></div>
  <div><p class="serif n">3</p><p class="t">Start your focus block.</p></div>
 </div>
 <p class="serif" style="position:absolute;left:110px;bottom:110px;font-size:46px;font-style:italic;color:var(--mut)">There's a note from me inside. Dr. Annie</p>
</div>
<div class="ph" style="left:1000px;top:0;width:1000px;height:2000px;background-image:url({P("p18.jpg")});background-size:auto 2000px;background-position:47% 50%"></div>''',
'''.rs{margin-top:90px}.rs>div{display:flex;gap:40px;align-items:baseline;padding:36px 0;border-top:2px solid rgba(3,45,33,.15)}
.n{font-size:92px;color:var(--y);font-weight:600;width:64px;flex:none;-webkit-text-stroke:2px var(--g);color:transparent}.t{font-size:58px;line-height:1.2;color:var(--ink)}''')

# 06B: ritual as three real moments
mom=lambda img,pos,n,t: f'<div class="m"><div class="mp" style="background-image:url({P(img)});background-position:{pos}"></div><p class="serif mn">{n}</p><p class="mt">{t}</p></div>'
page('06B_ritual', f'''
<div style="position:absolute;inset:0;background:var(--c);padding:110px 90px">
 <p class="mono" style="font-size:40px;color:var(--g)">How I take it</p>
 <p class="serif" style="font-size:100px;font-weight:500;color:var(--g);margin-top:22px;letter-spacing:-.015em">Capsule in. Phone in. Focus on.</p>
 <div class="ms">
  {mom("p38.jpg","35% 50%","1","One capsule after breakfast.")}
  {mom("p18.jpg","50% 45%","2","Phone goes in the box.")}
  {mom("p36.jpg","60% 50%","3","Then, just work.")}
 </div>
</div>''', '''.ms{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:80px}
.mp{height:1180px;border-radius:34px;background-size:cover}
.mn{font-size:70px;font-weight:600;color:var(--g);margin-top:34px}.mt{font-size:50px;line-height:1.2;margin-top:6px}''')

# 07: supplement facts, rebuilt crisp
rows=[('BacoMind® brahmi','Bacopa monnieri extract','300 mg','**'),('L-theanine','','80 mg','**'),('Caffeine (natural)','','40 mg','**'),('Vitamin B6','as pyridoxine HCl','2 mg','83%'),('Folic acid (B9)','','300 mcg DFE','100%'),('Vitamin B12','as cyanocobalamin','2.2 mcg','100%')]
tr=''.join(f'<tr><td><span class="in">{a}</span>{"<br><span class=sub>"+b+"</span>" if b else ""}</td><td class="r">{c}</td><td class="r">{d}</td></tr>' for a,b,c,d in rows)
page('07_facts', f'''
<div style="position:absolute;inset:0;background:var(--g);color:var(--c);padding:110px 110px">
 <p class="serif" style="font-size:104px;line-height:1.04;font-weight:500;letter-spacing:-.015em">Nothing hidden.</p>
 <p class="serif" style="font-size:64px;font-style:italic;color:var(--sage);margin-top:18px">Every milligram is on the label.</p>
 <div style="display:flex;gap:60px;margin-top:70px;align-items:stretch">
  <div class="tb"><p class="mono" style="font-size:34px;color:var(--g);padding:0 0 22px">Supplement facts · 1 capsule</p>
   <table><thead><tr><th>Each capsule</th><th class="r">Amount</th><th class="r">%RDA*</th></tr></thead><tbody>{tr}</tbody></table>
   <p class="fn">*ICMR / FSS guidelines, moderate work, men. **RDA not established.</p></div>
  <div class="ph" style="position:relative;flex:none;width:520px;border-radius:32px;background-image:url({P("p24.jpg")});background-position:76% 55%"></div>
 </div>
 <p style="position:absolute;left:110px;right:110px;bottom:100px;font-size:36px;line-height:1.4;color:var(--sage)">Lab report for every batch is on our website. Veg capsule (HPMC). Contains 40 mg caffeine. For adults 18+. Not for pregnancy, breastfeeding or caffeine sensitivity. FSSAI Lic. 11526998000585.</p>
</div>''', '''.tb{flex:1;background:var(--c);color:var(--ink);border-radius:32px;padding:50px 54px}
table{width:100%;border-collapse:collapse;font-size:50px}th{font-size:32px;text-align:left;color:var(--mut);font-weight:600;padding:16px 0;border-bottom:3px solid var(--g)}
td{padding:40px 0;border-bottom:2px solid #d9d3c4;vertical-align:top}.r{text-align:right;white-space:nowrap;padding-left:30px}
.in{font-weight:600;color:var(--g)}.sub{font-size:30px;color:var(--mut)}.fn{font-size:28px;color:var(--mut);margin-top:24px}''')

# 08 optional: early testers
q=lambda t,n: f'<div class="q"><p class="serif qt">&ldquo;{t}&rdquo;</p><p class="qn">{n}</p></div>'
page('08_testers', f'''
<div style="position:absolute;inset:0;background:var(--c)"></div>
<div class="ph" style="left:100px;top:560px;width:820px;height:1120px;border-radius:36px;background-image:url({P("p36.jpg")});background-position:30% 50%"></div>
<div style="position:absolute;left:0;top:0;width:2000px;height:520px;padding:120px 100px 0">
 <p class="mono" style="font-size:40px;color:var(--g)">Before we launched</p>
 <p class="serif" style="font-size:104px;line-height:1.05;font-weight:500;color:var(--g);margin-top:24px;letter-spacing:-.015em">We gave it to people first.</p>
</div>
<div style="position:absolute;left:1000px;top:520px;width:1000px;height:1480px;padding:40px 100px 0 20px">
 <div style="margin-top:0">
  {q("The afternoon slump hit me far less often. I felt clearer and more focused through the day.","Akansh Jain · startup founder")}
  {q("My afternoon energy dips were milder and the brain fog lifted.","Raghav Daga · corporate professional")}
  {q("My brain fog eased, and I could concentrate for longer without losing focus.","Rajesh Rathi · businessman")}
 </div>
 <p style="position:fixed;left:100px;right:100px;bottom:100px;font-size:34px;line-height:1.4;color:var(--mut)">Early testers, who received free product. Their words, unedited. Individual experiences vary.</p>
</div>''', '''.q{border-left:8px solid var(--y);padding:6px 0 6px 44px;margin-bottom:64px}
.qt{font-size:54px;line-height:1.22;color:var(--g);font-style:italic}.qn{font-size:40px;color:var(--mut);margin-top:24px;font-weight:600}''')
print('ok')
