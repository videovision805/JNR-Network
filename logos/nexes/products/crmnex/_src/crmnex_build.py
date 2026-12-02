import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'

def base_tile():
    return rrect(40,44,214,216,34)

def contact_badge():
    # small floating "contact" badge: circle (head) + arc (shoulders), top-right, self-contained
    head = Point(228,34).buffer(14, resolution=48)
    shoulders = Point(228,76).buffer(22, resolution=48).intersection(box(198,34,258,64))
    return unary_union([head, shoulders])

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def crmnex_symbol(color, accent=None, nw=34):
    base = base_tile()
    badge = contact_badge()
    shape = unary_union([base, badge])
    if accent:
        left = stroke_poly(LV_, nw, cap='flat')
        right = stroke_poly(RV_, nw, cap='flat')
        diag = stroke_poly(DG_, nw, cap='flat')
        cut = shape.difference(left).difference(right).difference(diag)
        d = poly_to_svg_path(cut)
        out = f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'
        dd = poly_to_svg_path(diag.intersection(base.buffer(2)))
        out += f'<path d="{dd}" fill="{accent}"/>'
        ring = Point(228,34).buffer(14, resolution=48).difference(Point(228,34).buffer(9, resolution=48))
        out += f'<path d="{poly_to_svg_path(ring)}" fill="{accent}"/>'
        return out
    else:
        n_ = stroke_poly(FULL_, nw)
        final = shape.difference(n_)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/crm-black.svg','w').write(svg(256,256, crmnex_symbol(BLACK)))
    open('/tmp/cn/crm-dark.svg','w').write(svg(256,256, crmnex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/crm-light.svg','w').write(svg(256,256, crmnex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
