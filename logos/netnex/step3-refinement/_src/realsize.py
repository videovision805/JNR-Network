import os
OUT='/tmp/cn'
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'

css='''
*{box-sizing:border-box;margin:0;font-family:Poppins,Arial,sans-serif}
body{background:#e4e2ea;padding:30px;max-width:1000px}
h2{font-size:18px;color:#1B1035;margin:0 0 14px}
.sec{background:#fff;border-radius:14px;padding:24px 28px;margin-bottom:22px}
.browser{border-radius:10px;overflow:hidden;border:1px solid #d8d6e2;margin-bottom:14px}
.tabbar{display:flex;align-items:center;gap:8px;padding:8px 10px;background:#e7e5ee}
.tab{display:flex;align-items:center;gap:6px;background:#fff;border-radius:7px 7px 0 0;padding:6px 14px 6px 8px;font-size:11px;color:#333}
.tab img{width:16px;height:16px;display:block}
.header{display:flex;align-items:center;justify-content:space-between;padding:0 24px;height:64px}
.navlinks{display:flex;gap:22px;font-size:13px;opacity:.7}
.caption{font-size:11px;color:#8a85a0;margin-top:-6px;margin-bottom:14px}
.phone{width:220px;border:6px solid #1b1035;border-radius:28px;overflow:hidden}
.phoneheader{height:44px;display:flex;align-items:center;padding:0 14px}
.phonebody{height:160px}
.row{display:flex;gap:26px;flex-wrap:wrap}
.home{width:200px;border-radius:26px;padding:18px 16px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.appicon{width:48px;height:48px;border-radius:12px}
.fake{background:#ffffff33;border-radius:12px}
.applabel{font-size:9px;text-align:center;margin-top:4px;color:#fff;opacity:.85}
'''

def tabbar(fav):
    return f'''<div class="tabbar">
      <div class="tab"><img src="{fav}">NetNex — Cloud software for ISPs</div>
    </div>'''

def header(logo_svg, bg, fav, navcolor):
    return f'''<div class="browser">{tabbar(fav)}
      <div class="header" style="background:{bg}">
        <img src="{logo_svg}" style="height:34px">
        <div class="navlinks" style="color:{navcolor}">Products&nbsp;&nbsp;&nbsp;Pricing&nbsp;&nbsp;&nbsp;Docs&nbsp;&nbsp;&nbsp;Log in</div>
      </div>
    </div>'''

def phone(logo_svg, bg, fav, bodybg):
    return f'''<div class="phone">
      <div class="phoneheader" style="background:{bg}"><img src="{logo_svg}" style="height:22px"></div>
      <div class="phonebody" style="background:{bodybg}"></div>
    </div>'''

def homescreen(icon_svg, wallpaper, label_color):
    cells=''.join('<div><div class="appicon fake"></div></div>' for _ in range(2))
    main=f'<div><img src="{icon_svg}" class="appicon"><div class="applabel" style="color:{label_color}">NetNex</div></div>'
    rest=''.join('<div><div class="appicon fake"></div></div>' for _ in range(6))
    return f'<div class="home" style="background:{wallpaper}">{cells}{main}{rest}</div>'

html=f'''<html><head><meta charset="utf-8"><style>{css}</style></head><body>

<div class="sec">
<h2>Website header — real size (logo ≈ 34–36 px tall)</h2>
{header('d1-lockup-dark.svg', PURPLE, 'd1-favsimple-dark.svg', '#ffffffb0')}
<div class="caption">Dark theme (night)</div>
{header('d1-lockup-light.svg', LAV, 'd1-favsimple-light.svg', '#1B1035b0')}
<div class="caption">Light theme (day)</div>
</div>

<div class="sec">
<h2>Mobile header &amp; browser favicon tab — real size</h2>
<div class="row">
{phone('d1-icon-dark.svg', PURPLE, 'd1-favsimple-dark.svg', '#241a3d')}
{phone('d1-icon-light.svg', LAV, 'd1-favsimple-light.svg', '#ffffff')}
</div>
</div>

<div class="sec">
<h2>App icon on the home screen — light &amp; dark wallpaper</h2>
<div class="row">
{homescreen('d1-icon-dark.svg', '#2a2140', '#fff')}
{homescreen('d1-icon-light.svg', '#c9c5da', '#1B1035')}
</div>
</div>

</body></html>'''
open(f'{OUT}/realsize.html','w').write(html)
print('ok')
