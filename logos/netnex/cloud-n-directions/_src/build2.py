import sys; sys.path.insert(0,'/tmp/cn')
from geo import *
PURPLE='#1B1035'; GREEN='#3DFF9A'; LAV='#F7F5FC'; CHARCOAL='#1F1B2E'; BLACK='#000'

def cloud_base():
    base = rrect(50,150,214,200,24)
    lobeA = circle(160,116,60)
    lobeB = circle(94,128,42)
    return unary_union([base,lobeA,lobeB])

NPTS=[(92,172),(92,90),(166,172),(166,90)]

def line_cloud_n(color, accent, sw=15, node_r=11):
    cloud = cloud_base()
    d = poly_to_svg_path(cloud)
    out = f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>'
    npath = 'M'+' L'.join(f'{x},{y}' for x,y in NPTS)
    out += f'<path d="{npath}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
    for i,(x,y) in enumerate(NPTS):
        c = accent if i==3 else color
        out += f'<circle cx="{x}" cy="{y}" r="{node_r}" fill="{c}"/>'
    return out

if __name__=='__main__':
    open('/tmp/cn/d2-black.svg','w').write(svg(256,256, line_cloud_n(BLACK,BLACK)))
    open('/tmp/cn/d2-dark.svg','w').write(svg(256,256, line_cloud_n(LAV,GREEN), PURPLE))
    open('/tmp/cn/d2-light.svg','w').write(svg(256,256, line_cloud_n(PURPLE,GREEN), LAV))
    print('ok')
