import os
D=os.path.dirname(os.path.abspath(__file__))
FONTS='<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Serif:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Public+Sans:wght@400;500;600&display=swap" rel="stylesheet">'
CSS='''
:root{--g:#032d21;--c:#f3f0ea;--y:#f2c14e;--ink:#1d2a24;--mut:#55625b;--rule:rgba(3,45,33,.16)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:2000px;height:2000px;background:var(--c)}
.k{width:2000px;height:2000px;position:relative;overflow:hidden;font-family:'Public Sans',sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.s{font-family:'IBM Plex Serif',Georgia,serif;color:var(--g);font-weight:400;letter-spacing:-.012em}
.s b{font-weight:700}
.ph{position:absolute;background-repeat:no-repeat}
'''
def page(name, body, extra=''):
    html=f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}{extra}</style></head><body><div class="k">{body}</div></body></html>'
    open(os.path.join(D,'html',name+'.html'),'w').write(html)
P=lambda f:f'../prep/{f}'

# 2. One capsule, three jobs (his "Here's how focus. works" language, on the spilled-jar photo)
rows=[('80&nbsp;mg L&#8209;theanine +<br>40&nbsp;mg natural caffeine','Paired 2:1 for calm, steady<br>focus within the hour.'),
      ('300&nbsp;mg BacoMind<sup>®</sup>&nbsp;brahmi','Studied over 12 weeks for memory and attention.'),
      ('Vitamins B6, B9 and B12','Everyday brain nutrition.')]
r=''.join(f'<div class="row"><p class="s rt"><b>{a}</b></p><p class="rd">{b}</p></div>' for a,b in rows)
page('2_one_capsule', f'''
<div class="ph" style="inset:0;background-image:url({P("p42comp.jpg")});background-size:cover"></div>
<p class="s" style="position:absolute;left:130px;top:150px;font-size:140px;line-height:1.03">One capsule.<br><b>Three jobs.</b></p>
<div style="position:absolute;left:130px;top:630px;width:800px">{r}</div>
<p style="position:absolute;left:130px;top:1790px;font-size:42px;color:var(--g);font-weight:600">Every dose on the label. No proprietary blend.</p>
''','''.row{border-top:2px solid var(--rule);padding:54px 0 62px}.rt{font-size:60px;line-height:1.15}
.rd{font-size:48px;line-height:1.34;color:var(--mut);margin-top:18px}''')

# 3. What to expect, on the thinking photo
steps=[('Day 1','Calm, focused energy<br>within the hour.'),('Week 1','Focus feels a little steadier.'),('Week 4','Afternoons feel less foggy.'),('Week 12','Attention and recall build.')]
st=''.join(f'<div class="st"><p class="s sl"><b>{a}</b></p><p class="sx">{b}</p></div>' for a,b in steps)
page('3_what_to_expect', f'''
<div class="ph" style="left:-420px;top:0;width:1600px;height:2000px;background-image:url({P("p30.jpg")});background-size:cover"></div>
<div style="position:absolute;left:790px;top:0;width:600px;height:2000px;background:linear-gradient(90deg,rgba(246,237,227,0),#f6ede3 62%)"></div>
<div style="position:absolute;left:1370px;top:0;width:640px;height:2000px;background:#f6ede3"></div>
<div style="position:absolute;left:1180px;top:190px;width:720px">
 <p class="s" style="font-size:108px;line-height:1.06">What to<br><b>expect</b></p>
 <div style="margin-top:90px">{st}</div>
 <p style="font-size:42px;line-height:1.4;color:var(--mut);margin-top:60px">Everyone is different.<br>Give it the full 12 weeks.</p>
</div>''','''.st{border-top:2px solid var(--rule);padding:40px 0 44px}.sl{font-size:66px}.sx{font-size:49px;line-height:1.3;color:var(--ink);margin-top:10px}''')

# 4. Trust: lab photo + real certification logos
page('4_made_by_doctors', f'''
<div class="ph" style="left:0;top:-80px;width:2000px;height:2500px;background-image:url({P("p32.jpg")});background-size:cover"></div>
<div style="position:absolute;left:0;top:1450px;width:2000px;height:550px;background:#f6f4ee"></div>
<p class="s" style="position:absolute;left:0;width:2000px;text-align:center;top:1505px;font-size:82px">Made by doctors, <b>not marketers.</b></p>
<div style="position:absolute;left:230px;width:1540px;top:1660px;height:280px;display:flex;justify-content:space-between;align-items:center"><img src="{P("logo0.png")}" style="height:120px"><img src="{P("logo1.png")}" style="height:190px"><img src="{P("logo2.png")}" style="height:200px"><img src="{P("logo3.png")}" style="height:190px"></div>
''')

# 5. Ritual, three moments
cards=[('p38.jpg','50% 40%','One capsule before<br>focused work.'),('p18.jpg','50% 45%','Phone goes<br>in the box.'),('p35.jpg','50% 30%','Lock in.')]
cs=''.join(f'<div class="cd"><div class="im" style="background-image:url({P(f)});background-position:{pos}"></div><p class="s cap">{t}</p></div>' for f,pos,t in cards)
page('5_ritual', f'''
<p class="s" style="position:absolute;left:0;width:2000px;text-align:center;top:165px;font-size:110px;line-height:1.08">Capsule in. Phone in. <b>Lock in.</b></p>
<div style="position:absolute;left:110px;top:430px;width:1780px;display:grid;grid-template-columns:repeat(3,1fr);gap:40px">{cs}</div>
''','''.im{width:100%;height:1250px;background-size:cover;border-radius:10px}.cap{font-size:56px;line-height:1.2;margin-top:44px;text-align:center}''')
print('ok')
