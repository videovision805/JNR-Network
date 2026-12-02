import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'

def base_tile():
    return rrect(40,44,214,216,34)

def growth_bars():
    # 3 ascending bars to the right of the tile, like a small growth chart
    bars=[]
    heights=[16,26,38]
    x0=218
    base_y=172
    w=9
    gap=12
    for i,h in enumerate(heights):
        x=x0+i*gap
        bars.append(box(x, base_y-h, x+w, base_y).buffer(1.5, join_style=1, resolution=8))
    return bars

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def biznex_symbol(color, accent=None, nw=34):
    base = base_tile()
    bars = growth_bars()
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
        lit = poly_to_svg_path(bars[-1])
        out += f'<path d="{lit}" fill="{accent}"/>'
        return out
    else:
        n_ = stroke_poly(FULL_, nw)
        final = shape.difference(n_)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/biz-black.svg','w').write(svg(256,256, biznex_symbol(BLACK)))
    open('/tmp/cn/biz-dark.svg','w').write(svg(256,256, biznex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/biz-light.svg','w').write(svg(256,256, biznex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
