import math
from shapely.geometry import Point, box, LineString
from shapely.ops import unary_union

def circle(cx,cy,r,res=96):
    return Point(cx,cy).buffer(r, resolution=res)

def rrect(x0,y0,x1,y1,r,res=64):
    if r<=0: return box(x0,y0,x1,y1)
    return box(x0+r,y0+r,x1-r,y1-r).buffer(r, resolution=res, join_style=1)

def stroke_poly(points, width, cap='round', join='round', res=48):
    ls = LineString(points)
    cs = {'round':1,'flat':2,'square':3}[cap]
    js = {'round':1,'mitre':2,'bevel':3}[join]
    return ls.buffer(width/2, cap_style=cs, join_style=js, resolution=res)

def simplify(poly, tol=0.35):
    return poly.simplify(tol, preserve_topology=True)

def ring_to_path(coords):
    pts=list(coords)
    if len(pts)>1 and pts[0]==pts[-1]: pts=pts[:-1]
    d='M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)+' Z'
    return d

def poly_to_svg_path(poly, tol=0.35):
    poly = simplify(poly, tol)
    polys=[poly] if poly.geom_type=='Polygon' else list(poly.geoms)
    d=''
    for p in polys:
        d+=ring_to_path(list(p.exterior.coords))+' '
        for ring in p.interiors:
            d+=ring_to_path(list(ring.coords))+' '
    return d.strip()

def svg(w,h,body,bg=None,title='NetNex'):
    b=f'<rect width="{w:g}" height="{h:g}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}"><title>{title}</title>{b}{body}</svg>\n'
