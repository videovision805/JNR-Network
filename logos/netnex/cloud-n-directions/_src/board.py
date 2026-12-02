import os
OUT='/tmp/cn'
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'

def svgtxt(name): return open(f'{OUT}/{name}').read()

dirs=[
 ('d1','1 — Solid Cloud N','Bold filled cloud silhouette; the N is cut as clean negative space. Strongest at favicon size, safest for app icons and small headers.'),
 ('d2','2 — Line / Network Cloud N','Cloud and N drawn as one connected monoline, with network-style nodes and a single neon-green node accent. Lighter, more futuristic — checked at 16 px.'),
 ('d3','3 — Stacked / Geometric Cloud N','A faceted, angular cloud built from straight-edged geometry, with the N integrated into its base via a bold neon-green diagonal. The most tech-forward option.'),
]

css='''
*{box-sizing:border-box;margin:0;font-family:Poppins,Arial,sans-serif}
body{background:#e4e2ea;padding:28px}
.dir{background:#fff;border-radius:16px;padding:26px 30px;margin-bottom:26px;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.hdr{display:flex;align-items:baseline;gap:14px;margin-bottom:6px}
.hdr b{font-size:22px;color:#1B1035}
.hdr span{font-size:14px;color:#55506b;max-width:760px}
.row{display:flex;gap:18px;align-items:center;margin-top:16px;flex-wrap:wrap}
.card{border-radius:10px;overflow:hidden;display:flex;align-items:center;justify-content:center}
.lockup{height:110px}
.lockup img{height:100%;display:block}
.tile{width:84px;height:84px;padding:6px}
.tile img{width:100%;height:100%}
.favwrap{display:flex;flex-direction:column;align-items:center;gap:4px}
.tab{display:flex;align-items:center;gap:6px;background:#d8d6e0;border-radius:8px 8px 0 0;padding:6px 10px 5px;font-size:11px;color:#333}
.tab img{display:block}
.lab{font-size:11px;color:#8a85a0;text-align:center;margin-top:3px}
'''

rows=''
for d,title,note in dirs:
    lockup_d = f'<div class="card" style="background:{PURPLE}"><div class="lockup"><img src="{d}-lockup-dark.svg"></div></div>'
    lockup_l = f'<div class="card" style="background:{LAV}"><div class="lockup"><img src="{d}-lockup-light.svg"></div></div>'
    icon_d = f'<div class="card tile" style="background:#201536"><img src="{d}-icon-dark.svg"></div>'
    icon_l = f'<div class="card tile" style="background:#eceaf2"><img src="{d}-icon-light.svg"></div>'
    fav32d = f'<div class="favwrap"><div class="tab"><img src="{d}-icon-dark.svg" style="width:16px;height:16px"><span>NetNex</span></div><div class="lab">tab 16px / dark</div></div>'
    fav16l = f'<div class="favwrap"><div class="tab" style="background:#fff"><img src="{d}-icon-light.svg" style="width:16px;height:16px"><span>NetNex</span></div><div class="lab">tab 16px / light</div></div>'
    fav32 = f'<div class="favwrap"><img src="{d}-icon-dark.svg" style="width:32px;height:32px;border-radius:7px"><div class="lab">32px</div></div>'
    rows += f'''<div class="dir">
      <div class="hdr"><b>{title}</b><span>{note}</span></div>
      <div class="row">{lockup_d}{lockup_l}{icon_d}{icon_l}{fav32d}{fav16l}{fav32}</div>
    </div>'''

html=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{rows}</body></html>'
open(f'{OUT}/board.html','w').write(html)
print('ok')
