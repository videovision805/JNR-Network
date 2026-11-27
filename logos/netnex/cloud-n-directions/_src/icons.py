import sys; sys.path.insert(0,'/tmp/cn')
from geo import svg

def symbol_body(path):
    return open(path).read().split('</title>')[1].split('</svg>')[0]

def app_icon(symbol_path, tile_color, pad_scale=0.72):
    body = symbol_body(symbol_path)
    S=256
    k=pad_scale
    off=(S-S*k)/2
    tile = f'<rect width="{S}" height="{S}" rx="56" fill="{tile_color}"/>'
    sym = f'<g transform="translate({off:g} {off:g}) scale({k:g})">{body}</g>'
    return svg(S,S, tile+sym)

if __name__=='__main__':
    PURPLE='#1B1035'; LAV='#F7F5FC'
    for d in ['d1','d2','d3']:
        open(f'/tmp/cn/{d}-icon-dark.svg','w').write(app_icon(f'/tmp/cn/{d}-dark.svg', PURPLE))
        open(f'/tmp/cn/{d}-icon-light.svg','w').write(app_icon(f'/tmp/cn/{d}-light.svg', LAV))
    print('ok')
