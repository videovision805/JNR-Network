import sys; sys.path.insert(0,'/tmp/cn')
from geo import *
from shapely.geometry import Polygon
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'; BLACK='#000'

CLOUD_PTS=[
 (58,198),(38,180),(38,138),(74,98),(112,68),(150,54),(196,80),(220,128),
 (220,180),(200,198),
]

def cloud_base_geo():
    return Polygon(CLOUD_PTS)

LV=[(106,176),(106,92)]
RV=[(178,176),(178,92)]
DG=[(106,92),(178,176)]

def geo_cloud_n(color, accent, nw=32):
    cloud = cloud_base_geo()
    left = stroke_poly(LV, nw, cap='flat')
    right = stroke_poly(RV, nw, cap='flat')
    diag = stroke_poly(DG, nw, cap='flat')
    cut = cloud.difference(left).difference(right)
    d = poly_to_svg_path(cut)
    out = f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'
    dd = poly_to_svg_path(diag.intersection(cloud.buffer(2)))
    out += f'<path d="{dd}" fill="{accent}"/>'
    return out

if __name__=='__main__':
    open('/tmp/cn/d3-black.svg','w').write(svg(256,256, geo_cloud_n(BLACK,BLACK)))
    open('/tmp/cn/d3-dark.svg','w').write(svg(256,256, geo_cloud_n(LAV,GREEN), PURPLE))
    open('/tmp/cn/d3-light.svg','w').write(svg(256,256, geo_cloud_n(PURPLE,GREEN), LAV))
    print('ok')
