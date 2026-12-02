import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'

def base_tile():
    return rrect(40,44,214,216,34)

def log_lines():
    # a small stack of "log entry" bars to the right of the tile, decreasing length top to bottom
    bars=[]
    widths=[32,24,16]
    x0=224
    y0=108
    for i,w in enumerate(widths):
        y=y0+i*26
        bars.append(stroke_poly([(x0,y),(x0+w,y)], 13, cap='round'))
    return bars

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def lognex_symbol(color, accent=None, nw=34):
    base = base_tile()
    bars = log_lines()
    shape = unary_union([base]+bars)
    if accent:
        left = stroke_poly(LV_, nw, cap='flat')
        right = stroke_poly(RV_, nw, cap='flat')
        diag = stroke_poly(DG_, nw, cap='flat')
        cut = shape.difference(left).difference(right).difference(diag)
        d = poly_to_svg_path(cut)
        out = f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'
        dd = poly_to_svg_path(diag.intersection(base.buffer(2)))
        out += f'<path d="{dd}" fill="{accent}"/>'
        # top (newest) log line lit green, drawn on top
        lit = poly_to_svg_path(bars[0])
        out += f'<path d="{lit}" fill="{accent}"/>'
        return out
    else:
        n_ = stroke_poly(FULL_, nw)
        final = shape.difference(n_)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/log-black.svg','w').write(svg(256,256, lognex_symbol(BLACK)))
    open('/tmp/cn/log-dark.svg','w').write(svg(256,256, lognex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/log-light.svg','w').write(svg(256,256, lognex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
