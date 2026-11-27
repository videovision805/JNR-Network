import sys; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'; BLACK='#000'; WHITE='#fff'

def cloud_base():
    base = rrect(50,150,214,200,24)
    lobeA = circle(160,116,60)
    lobeB = circle(94,128,42)
    return unary_union([base,lobeA,lobeB])

def n_centerline(w):
    pts=[(92,172),(92,90),(166,172),(166,90)]
    return stroke_poly(pts, w)

def solid_cloud_n(color, nw=34):
    cloud = cloud_base()
    n = n_centerline(nw)
    final = cloud.difference(n)
    d = poly_to_svg_path(final)
    return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'

if __name__=='__main__':
    open('/tmp/cn/d1-black.svg','w').write(svg(256,256, solid_cloud_n(BLACK)))
    open('/tmp/cn/d1-dark.svg','w').write(svg(256,256, solid_cloud_n(GREEN), PURPLE))
    open('/tmp/cn/d1-light.svg','w').write(svg(256,256, solid_cloud_n(PURPLE), LAV))
    print('ok')
