import os
OUT='/tmp/cn'
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'; CORAL='#FF5C5C'

css='''
*{box-sizing:border-box;margin:0;font-family:Poppins,Arial,sans-serif}
body{width:1240px;background:#fff;padding:0}
.page{padding:46px 56px}
.kicker{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#8a85a0;font-weight:600}
h1{font-size:30px;color:#1B1035;margin:4px 0 2px}
.sub{font-size:13px;color:#8a85a0;margin-bottom:26px}
.logos{display:flex;gap:18px;margin-bottom:28px}
.logobox{flex:1;border-radius:14px;display:flex;align-items:center;justify-content:center;height:150px}
.logobox img{height:62%}
.section-title{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#1B1035;font-weight:700;margin:0 0 12px;border-bottom:2px solid #eee;padding-bottom:6px}
.grid2{display:grid;grid-template-columns:1.1fr 1fr;gap:30px;margin-bottom:28px}
.colors{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.sw{border-radius:10px;height:92px;display:flex;flex-direction:column;justify-content:flex-end;padding:8px;font-size:10.5px}
.sw b{font-size:11.5px;display:block}
.clear{position:relative;border-radius:12px;background:#f3f1f8;height:150px;display:flex;align-items:center;justify-content:center}
.clear img{height:56px}
.clear .box{position:absolute;border:1.5px dashed #9b93b5;border-radius:4px}
.sizes{font-size:12px;color:#3a3550;line-height:1.7}
.sizes b{color:#1B1035}
.dd{display:flex;gap:14px}
.dcard{flex:1;border-radius:10px;height:92px;position:relative;background:#1B1035;display:flex;align-items:center;justify-content:center;overflow:hidden}
.dcard img{height:52px;width:auto}
.dcard .x{position:absolute;top:6px;right:8px;color:#FF5C5C;font-weight:700;font-size:15px}
.dlab{font-size:10.5px;text-align:center;color:#6b6684;margin-top:5px}
.footer{display:flex;justify-content:space-between;font-size:10.5px;color:#9a93b2;margin-top:30px;border-top:1px solid #eee;padding-top:12px}
'''

html=f'''<html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="page">
<div class="kicker">NetNex — One-page brand sheet</div>
<h1>NetNex — Cloud N</h1>
<div class="sub">Logo design brief §10 handover · netnex.cloud · approved Direction 1 (Solid Cloud N)</div>

<div class="logos">
  <div class="logobox" style="background:{PURPLE}"><img src="dark/netnex-logo-primary-dark.svg"></div>
  <div class="logobox" style="background:{LAV}"><img src="light/netnex-logo-primary-light.svg"></div>
</div>

<div class="grid2">
  <div>
    <div class="section-title">Colour</div>
    <div class="colors">
      <div class="sw" style="background:{PURPLE};color:#fff"><b>Midnight Purple</b>#1B1035<br>Primary / dark bg</div>
      <div class="sw" style="background:{GREEN};color:#1B1035"><b>Neon Green</b>#3DFF9A<br>Accent only</div>
      <div class="sw" style="background:{LAV};color:#1B1035;border:1px solid #e5e2ee"><b>Soft Lavender White</b>#F7F5FC<br>Light bg</div>
      <div class="sw" style="background:{CHARCOAL};color:#fff"><b>Charcoal</b>#1F1B2E<br>Text, neutral</div>
      <div class="sw" style="background:{CORAL};color:#fff"><b>Coral</b>#FF5C5C<br>Alert only — never in logo</div>
    </div>
  </div>
  <div>
    <div class="section-title">Clear space &amp; minimum size</div>
    <div class="clear">
      <div class="box" style="top:30px;left:120px;right:120px;bottom:30px"></div>
      <img src="dark/netnex-icon-dark.svg" style="filter:none">
    </div>
    <div class="sizes" style="margin-top:10px">
      Clear space = the height of the <b>N</b> inside the symbol, kept free on all sides.<br>
      Minimum width — full horizontal logo: <b>120 px</b>. Stacked lockup: <b>96 px</b> wide.
      Icon/symbol alone: <b>20 px</b>; below that use the favicon-simple cut (16–32 px).
    </div>
  </div>
</div>

<div class="section-title">Icon, favicon &amp; app icon</div>
<div class="logos" style="margin-bottom:28px">
  <div class="logobox" style="background:{PURPLE};height:120px"><img src="dark/netnex-icon-dark.svg"></div>
  <div class="logobox" style="background:#eceaf2;height:120px"><img src="light/netnex-icon-light.svg"></div>
  <div class="logobox" style="background:{PURPLE};height:120px"><img src="dark/netnex-app-icon-dark.svg" style="height:78%"></div>
  <div class="logobox" style="background:#eceaf2;height:120px"><img src="light/netnex-app-icon-light.svg" style="height:78%"></div>
</div>

<div class="section-title">Do / don't</div>
<div class="dd">
  <div><div class="dcard"><img src="dark/netnex-icon-dark.svg"></div><div class="dlab">Correct — green as one accent only</div></div>
  <div><div class="dcard"><img src="dark/netnex-icon-dark.svg" style="filter:hue-rotate(160deg)"><div class="x">×</div></div><div class="dlab">Don't recolour the mark</div></div>
  <div><div class="dcard"><img src="dark/netnex-icon-dark.svg" style="transform:scaleX(1.4)"><div class="x">×</div></div><div class="dlab">Don't stretch</div></div>
  <div><div class="dcard" style="background:{GREEN}"><img src="dark/netnex-icon-dark.svg" style="filter:none"><div class="x">×</div></div><div class="dlab">Don't place on a green background</div></div>
</div>

<div class="footer"><span>NetNex — netnex.cloud — logo design brief handover</span><span>Direction 1 · Solid Cloud N · approved §4</span></div>
</div></body></html>'''
open(f'{OUT}/brandsheet.html','w').write(html)
print('ok')
