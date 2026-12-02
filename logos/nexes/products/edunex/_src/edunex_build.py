import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
from shapely.geometry import Polygon
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'

def base_tile():
    return rrect(40,58,214,216,34)

def grad_cap(cx=127, cy=50, w=70, h=24):
    # flat diamond "mortarboard" top
    top = Polygon([(cx-w/2,cy),(cx,cy-h/2),(cx+w/2,cy),(cx,cy+h/2)])
    stem = stroke_poly([(cx+w/2-6,cy+2),(cx+w/2-6,cy+22)], 9, cap='round')
    button = Point(cx,cy).buffer(7, resolution=48)
    return unary_union([top, stem, button])

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def edunex_symbol(color, accent=None, nw=34):
    base = base_tile()
    cap = grad_cap()
    shape = unary_union([base, cap])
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
    open('/tmp/cn/edu-black.svg','w').write(svg(256,256, edunex_symbol(BLACK)))
    open('/tmp/cn/edu-dark.svg','w').write(svg(256,256, edunex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/edu-light.svg','w').write(svg(256,256, edunex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
