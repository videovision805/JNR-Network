import sys; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'; BLACK='#000'; WHITE='#fff'

def cloud_base():
    base = rrect(50,150,214,200,24)
    lobeA = circle(160,116,60)
    lobeB = circle(94,128,42)
    return unary_union([base,lobeA,lobeB])

LV=[(92,172),(92,98)]
RV=[(166,172),(166,98)]
DG=[(92,98),(166,172)]
FULL=[(92,172),(92,98),(166,172),(166,98)]

def solid_cloud_n(color, accent=None, nw=34):
    cloud = cloud_base()
    if accent:
        left = stroke_poly(LV, nw, cap='flat')
        right = stroke_poly(RV, nw, cap='flat')
        diag = stroke_poly(DG, nw, cap='flat')
        cut = cloud.difference(left).difference(right).difference(diag)
        d = poly_to_svg_path(cut)
        out = f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'
        dd = poly_to_svg_path(diag.intersection(cloud.buffer(2)))
        out += f'<path d="{dd}" fill="{accent}"/>'
        return out
    else:
        n = stroke_poly(FULL, nw)
        final = cloud.difference(n)
        d = poly_to_svg_path(final)
        return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/d1-black.svg','w').write(svg(256,256, solid_cloud_n(BLACK)))
    open('/tmp/cn/d1-white.svg','w').write(svg(256,256, solid_cloud_n(WHITE)))
    open('/tmp/cn/d1-dark.svg','w').write(svg(256,256, solid_cloud_n(LAV, accent=GREEN), PURPLE))
    open('/tmp/cn/d1-light.svg','w').write(svg(256,256, solid_cloud_n(PURPLE, accent=GREEN), LAV))
    print('ok')
