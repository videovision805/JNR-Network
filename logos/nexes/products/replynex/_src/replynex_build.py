import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
from shapely.geometry import Polygon
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'

def base_tile():
    return rrect(40,44,214,216,34)

def chat_bubble():
    body = rrect(176,8,246,40,10)
    tail = Polygon([(188,40),(204,40),(186,52)])
    return unary_union([body, tail])

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def replynex_symbol(color, accent=None, nw=34):
    base = base_tile()
    bubble = chat_bubble()
    shape = unary_union([base, bubble])
    if accent:
        left = stroke_poly(LV_, nw, cap='flat')
        right = stroke_poly(RV_, nw, cap='flat')
        diag = stroke_poly(DG_, nw, cap='flat')
        cut = shape.difference(left).difference(right).difference(diag)
        d = poly_to_svg_path(cut)
        out = f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'
        dd = poly_to_svg_path(diag.intersection(base.buffer(2)))
        out += f'<path d="{dd}" fill="{accent}"/>'
        dot = Point(228,24).buffer(5, resolution=48)
        out += f'<path d="{poly_to_svg_path(dot)}" fill="{accent}"/>'
        return out
    else:
        n_ = stroke_poly(FULL_, nw)
        final = shape.difference(n_)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/reply-black.svg','w').write(svg(256,256, replynex_symbol(BLACK)))
    open('/tmp/cn/reply-dark.svg','w').write(svg(256,256, replynex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/reply-light.svg','w').write(svg(256,256, replynex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
