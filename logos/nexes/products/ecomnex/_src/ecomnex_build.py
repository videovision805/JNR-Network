import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'

def base_tile():
    return rrect(40,58,214,216,34)

def bag_handle(cx=127, cy=58, r=34, width=14):
    pts = [(cx+r*math.cos(math.radians(a)), cy+r*math.sin(math.radians(a))) for a in
           [180+i*(180/30) for i in range(31)]]
    return stroke_poly(pts, width, cap='round')

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def ecomnex_symbol(color, accent=None, nw=34):
    base = base_tile()
    handle = bag_handle()
    shape = unary_union([base, handle])
    if accent:
        left = stroke_poly(LV_, nw, cap='flat')
        right = stroke_poly(RV_, nw, cap='flat')
        diag = stroke_poly(DG_, nw, cap='flat')
        cut = shape.difference(left).difference(right).difference(diag)
        d = poly_to_svg_path(cut)
        out = f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'
        dd = poly_to_svg_path(diag.intersection(base.buffer(2)))
        out += f'<path d="{dd}" fill="{accent}"/>'
        return out
    else:
        n_ = stroke_poly(FULL_, nw)
        final = shape.difference(n_)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/ecom-black.svg','w').write(svg(256,256, ecomnex_symbol(BLACK)))
    open('/tmp/cn/ecom-dark.svg','w').write(svg(256,256, ecomnex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/ecom-light.svg','w').write(svg(256,256, ecomnex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
