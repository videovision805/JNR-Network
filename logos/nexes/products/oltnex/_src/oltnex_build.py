import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'

def base_tile():
    return rrect(40,44,214,216,34)

def port_dots(n=4, cy=30, r=10, gap=26, cx0=96):
    return [Point(cx0+i*gap, cy).buffer(r, resolution=48) for i in range(n)]

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def oltnex_symbol(color, accent=None, nw=34):
    base = base_tile()
    dots = port_dots()
    shape = unary_union([base]+dots)
    if accent:
        left = stroke_poly(LV_, nw, cap='flat')
        right = stroke_poly(RV_, nw, cap='flat')
        diag = stroke_poly(DG_, nw, cap='flat')
        cut = shape.difference(left).difference(right).difference(diag)
        d = poly_to_svg_path(cut)
        out = f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'
        dd = poly_to_svg_path(diag.intersection(base.buffer(2)))
        out += f'<path d="{dd}" fill="{accent}"/>'
        # one lit port indicator, drawn on top (small solid dot), outside the cut area (last dot)
        last = dots[-1]
        lit = poly_to_svg_path(last)
        out += f'<path d="{lit}" fill="{accent}"/>'
        return out
    else:
        n_ = stroke_poly(FULL_, nw)
        final = shape.difference(n_)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/olt-black.svg','w').write(svg(256,256, oltnex_symbol(BLACK)))
    open('/tmp/cn/olt-dark.svg','w').write(svg(256,256, oltnex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/olt-light.svg','w').write(svg(256,256, oltnex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
