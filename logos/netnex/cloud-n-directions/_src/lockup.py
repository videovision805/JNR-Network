import sys; sys.path.insert(0,'/tmp/cn'); sys.path.insert(0,'/tmp/nn')
from geo import svg
from fontpath import text_path
from fontTools.ttLib import TTFont
FB='/tmp/nn/fonts/node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff'
FR='/tmp/nn/fonts/node_modules/@fontsource/poppins/files/poppins-latin-400-normal.woff'
CAPB=TTFont(FB)['OS/2'].sCapHeight/TTFont(FB)['head'].unitsPerEm
CAPR=TTFont(FR)['OS/2'].sCapHeight/TTFont(FR)['head'].unitsPerEm

def word(text,color,cap_px,x,baseline_y,font=FB,cap=CAPB,track=8):
    size=cap_px/cap
    d,w,c,xh=text_path(font,text,track,size)
    return f'<path d="{d}" fill="{color}" transform="translate({x:g} {baseline_y:g})"/>', w

def symbol_markup(path):
    return open(path).read().split('</title>')[1].split('</svg>')[0]

def lockup(symbol_svg_path, name_color, tag_color, bg, cap=64, tag_cap=24, sym_h=None, with_tag=True, w_pad=60):
    sym_body = symbol_markup(symbol_svg_path)
    sh = sym_h or (cap*256/150)
    _,ww = word('NetNex','#000',cap,0,0)
    _,tw = word('Cloud software for ISPs','#000',tag_cap,0,0,font=FR,cap=CAPR,track=14)
    content_w = max(ww, tw) if with_tag else ww
    gap = cap*0.55
    P=w_pad
    th = tag_cap
    tag_gap = cap*0.28
    name_block_h = cap + (tag_gap+th if with_tag else 0)
    H = max(sh, name_block_h) + 2*P
    W = P + sh + gap + content_w + P
    cy_sym = H/2
    k = sh/256
    sym = f'<g transform="translate({P:g} {cy_sym-sh/2:g}) scale({k:g})">{sym_body}</g>'
    text_top = cy_sym - name_block_h/2
    name_path,_ = word('NetNex', name_color, cap, P+sh+gap, text_top+cap*0.78)
    out = sym+name_path
    if with_tag:
        tag_path,_ = word('Cloud software for ISPs', tag_color, th, P+sh+gap, text_top+cap*0.95+tag_gap+th*0.62, font=FR, cap=CAPR, track=14)
        out += tag_path
    return svg(W,H,out,bg)

if __name__=='__main__':
    PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'
    for d in ['d1','d2','d3']:
        open(f'/tmp/cn/{d}-lockup-dark.svg','w').write(lockup(f'/tmp/cn/{d}-dark.svg', LAV, LAV, PURPLE))
        open(f'/tmp/cn/{d}-lockup-light.svg','w').write(lockup(f'/tmp/cn/{d}-dark.svg'.replace('-dark','-light'), PURPLE, CHARCOAL, LAV))
    print('ok')
