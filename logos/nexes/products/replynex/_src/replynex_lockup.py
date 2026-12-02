import sys; sys.path.insert(0,'/tmp/cn'); sys.path.insert(0,'/tmp/nn')
from geo import svg
from fontpath import text_path
from fontTools.ttLib import TTFont
FB='/tmp/nn/fonts/node_modules/@fontsource/poppins/files/poppins-latin-600-normal.woff'
CAPB=TTFont(FB)['OS/2'].sCapHeight/TTFont(FB)['head'].unitsPerEm
PURPLE='#1B1035'; LAV='#F7F5FC'

def symbol_markup(path):
    return open(path).read().split('</title>')[1].split('</svg>')[0]
def word(text,color,cap_px,track=8):
    size=cap_px/CAPB
    d,w,c,xh=text_path(FB,text,track,size)
    return d,w
def lockup(name, symbol_path, color, bg, cap=64, w_pad=56):
    sh = cap*256/150
    d,ww = word(name,'#000',cap)
    gap = cap*0.55; P=w_pad
    H = cap+2*P; W = P+sh+gap+ww+P; cy=H/2
    k = sh/256
    sym = f'<g transform="translate({P:g} {cy-sh/2:g}) scale({k:g})">{symbol_markup(symbol_path)}</g>'
    name_path = f'<path d="{d}" fill="{color}" transform="translate({P+sh+gap:g} {cy+cap*0.36:g})"/>'
    return svg(W,H,sym+name_path,bg,name)
if __name__=='__main__':
    open('/tmp/cn/replynex2-dark.svg','w').write(lockup('ReplyNex','/tmp/cn/reply-dark.svg', LAV, PURPLE))
    open('/tmp/cn/replynex2-light.svg','w').write(lockup('ReplyNex','/tmp/cn/reply-light.svg', PURPLE, LAV))
    print('ok')
