FONTS='<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Serif:ital,wght@0,400;0,600;1,400&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'
BASE='''*{box-sizing:border-box;margin:0;padding:0}:root{--g:#032d21;--c:#f3f0ea;--y:#f2c14e;--ink:#1d2a24;--mut:#5b6861}
body{font-family:'Public Sans',sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
.s{font-family:'IBM Plex Serif',serif}.bg{position:absolute;inset:0;background-size:100% 100%}.scrim{position:absolute;inset:0;background:rgba(3,20,14,.38)}
.tog{display:flex;background:#e6e1d6;border-radius:999px;padding:3px}.tog span{flex:1;text-align:center;border-radius:999px;font-weight:600;color:#55625b}.tog .on{background:#fff;color:var(--g);box-shadow:0 1px 3px rgba(0,0,0,.08)}
.inp{display:flex;align-items:center;background:#fff;border:1.5px solid #d6cfbf;border-radius:12px;color:#8a938e}.inp b{color:var(--ink);font-weight:500;border-right:1px solid #e1dbcf}
.btn{background:var(--g);color:#fff;border-radius:12px;text-align:center;font-weight:600}
.x{position:absolute;border-radius:50%;background:rgba(3,45,33,.07);display:flex;align-items:center;justify-content:center;color:var(--g)}
'''
def w(n,body,css,W,H):
    open(n+'.html','w').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{BASE}{css}html,body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}</style></head><body>{body}</body></html>')
# MOBILE proposed: bottom sheet
sheet='''<div class="sh">
 <div class="grab"></div><div class="x" style="right:14px;top:14px;width:36px;height:36px;font-size:20px">&times;</div>
 <p class="s h">Your brain can think it over. <i>Your 10% will wait.</i></p>
 <p class="sub"><b>10% off your first order</b> + our free guide, <i>Use it, or lose it.</i></p>
 <div class="tog" style="margin-top:14px;height:38px;font-size:14px"><span class="on" style="line-height:32px">WhatsApp</span><span style="line-height:32px">Email</span></div>
 <div class="inp" style="margin-top:10px;height:48px;font-size:16px"><b style="padding:0 12px">+91</b><span style="padding-left:12px">WhatsApp number</span></div>
 <div class="btn" style="margin-top:10px;height:50px;line-height:50px;font-size:16px">Get my 10% + the guide</div>
 <p class="fine">Code shows on screen and comes on WhatsApp. No spam.</p>
 <p class="no">No thanks</p>
</div>'''
w('m_proposed',f'<div class="bg" style="background-image:url(smb_fold_clean.png)"></div><div class="scrim"></div>{sheet}',
'''.sh{position:absolute;left:0;right:0;bottom:0;background:var(--c);border-radius:22px 22px 0 0;padding:22px 20px 14px;box-shadow:0 -8px 30px rgba(0,0,0,.18)}
.grab{position:absolute;left:50%;top:8px;width:40px;height:4px;border-radius:4px;background:#cfc8b8;transform:translateX(-50%)}
.h{font-size:23px;line-height:1.18;color:var(--g);padding-right:34px}.h i{color:#1f6b4c}
.sub{font-size:14.5px;line-height:1.4;margin-top:8px;color:var(--ink)}.fine{font-size:11.5px;color:var(--mut);text-align:center;margin-top:8px}.no{text-align:center;font-size:13.5px;color:var(--mut);text-decoration:underline;margin-top:6px}''',390,664)
# MOBILE success
succ='''<div class="sh"><div class="grab"></div><div class="x" style="right:14px;top:14px;width:36px;height:36px;font-size:20px">&times;</div>
<p class="s h">Done. <i>Here's your 10%.</i></p>
<div class="code"><span>YOURCODE10</span><em>Copy</em></div>
<p class="sub">Use it at checkout. We've also sent it, with the guide, to your WhatsApp.</p>
<div class="btn" style="margin-top:14px;height:50px;line-height:50px;font-size:16px">Back to focus.</div></div>'''
w('m_success',f'<div class="bg" style="background-image:url(smb_fold_clean.png)"></div><div class="scrim"></div>{succ}',
'''.sh{position:absolute;left:0;right:0;bottom:0;background:var(--c);border-radius:22px 22px 0 0;padding:24px 20px 22px;box-shadow:0 -8px 30px rgba(0,0,0,.18)}
.grab{position:absolute;left:50%;top:8px;width:40px;height:4px;border-radius:4px;background:#cfc8b8;transform:translateX(-50%)}
.h{font-size:24px;color:var(--g)}.h i{color:#1f6b4c}.sub{font-size:14.5px;line-height:1.45;margin-top:12px}
.code{margin-top:14px;display:flex;justify-content:space-between;align-items:center;border:2px dashed #1f6b4c;border-radius:12px;padding:12px 16px;background:#fff}
.code span{font-family:'IBM Plex Serif',serif;font-weight:600;font-size:22px;letter-spacing:.06em;color:var(--g)}.code em{font-style:normal;font-weight:600;font-size:14px;color:#1f6b4c}''',390,664)
# DESKTOP proposed: compact modal
modal='''<div class="md"><div class="lp"><p class="s big">10<sup>%</sup></p><p class="off">off your first order</p><p class="gd">+ free guide<br><span class="s">Use it, or lose it.</span></p></div>
<div class="rp"><div class="x" style="right:14px;top:14px;width:30px;height:30px;font-size:18px">&times;</div>
<p class="s h">Your brain can think it over. <i>Your 10% will wait.</i></p>
<p class="sub">Get your 10% code and our free guide: 8 research-backed habits to stay sharp in the age of AI.</p>
<div class="tog" style="margin-top:16px;height:38px;font-size:14px"><span class="on" style="line-height:32px">WhatsApp</span><span style="line-height:32px">Email</span></div>
<div class="inp" style="margin-top:10px;height:46px;font-size:15px"><b style="padding:0 12px">+91</b><span style="padding-left:12px">WhatsApp number</span></div>
<div class="btn" style="margin-top:10px;height:48px;line-height:48px;font-size:15.5px">Get my 10% + the guide</div>
<p class="no">No thanks</p></div></div>'''
w('d_proposed',f'<div class="bg" style="background-image:url(smb_desk_clean.png)"></div>{modal}',
'''.md{position:absolute;left:80px;bottom:36px;width:640px;display:flex;border-radius:22px;overflow:hidden;box-shadow:0 18px 50px rgba(3,45,33,.35),0 0 0 1px rgba(3,45,33,.08)}
.lp{width:200px;background:var(--g);color:var(--c);padding:34px 26px;display:flex;flex-direction:column}.big{font-size:76px;line-height:1;color:var(--c)}.big sup{font-size:34px}
.off{color:var(--y);font-weight:600;font-size:15px;margin-top:6px}.gd{margin-top:auto;font-size:13px;color:#c9d6cf}.gd span{font-size:19px;color:var(--c)}
.rp{flex:1;background:var(--c);padding:32px 34px 22px;position:relative}.h{font-size:27px;line-height:1.16;color:var(--g);padding-right:24px}.h i{color:#1f6b4c}
.sub{font-size:14.5px;line-height:1.45;margin-top:10px}.no{text-align:center;font-size:13px;color:var(--mut);text-decoration:underline;margin-top:10px}''',1440,900)
print('ok')
