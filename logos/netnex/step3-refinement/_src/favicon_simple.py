import sys; sys.path.insert(0,'/tmp/cn')
from geo import svg
from build1 import solid_cloud_n
PURPLE='#1B1035'; LAV='#F7F5FC'
open('/tmp/cn/d1-favicon-dark.svg','w').write(svg(256,256, solid_cloud_n(LAV), PURPLE))
open('/tmp/cn/d1-favicon-light.svg','w').write(svg(256,256, solid_cloud_n(PURPLE), LAV))
print('ok')
