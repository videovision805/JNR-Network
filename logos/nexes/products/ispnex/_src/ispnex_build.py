import sys, math; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; BLACK='#000'; WHITE='#fff'

def arc_pts(cx,cy,r,a0,a1,n=40):
    return [(cx+r*math.cos(math.radians(a)), cy+r*math.sin(math.radians(a))) for a in
            [a0+(a1-a0)*i/n for i in range(n+1)]]

def signal_arcs(cx,cy,radii,width,a0=-92,a1=2):
    polys=[]
    for r in radii:
        pts = arc_pts(cx,cy,r,a0,a1)
        polys.append(stroke_poly(pts, width, cap='round'))
    return unary_union(polys)

def base_tile():
    return rrect(40,44,214,216,34)

LV_=[(92,172),(92,98)]
RV_=[(166,172),(166,98)]
DG_=[(92,98),(166,172)]
FULL_=[(92,172),(92,98),(166,172),(166,98)]

def ispnex_symbol(color, accent=None, nw=34):
    base = base_tile()
    arcs = signal_arcs(208,50,[13,25,37], 9)
    shape = unary_union([base, arcs])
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
        n = stroke_poly(FULL_, nw)
        final = shape.difference(n)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/isp-black.svg','w').write(svg(256,256, ispnex_symbol(BLACK)))
    open('/tmp/cn/isp-dark.svg','w').write(svg(256,256, ispnex_symbol(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/isp-light.svg','w').write(svg(256,256, ispnex_symbol(PURPLE, accent=GREEN), LAV))
    print('ok')
