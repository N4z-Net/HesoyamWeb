from PIL import Image
from collections import deque
from pathlib import Path

folder = Path(__file__).parent / 'assets'
for name in ['jet-black', 'forest-green', 'terracotta-rust', 'slate-navy', 'cream-oatmeal', 'olive-sage-reference']:
    path = folder / f'{name}.webp'
    im = Image.open(path).convert('RGBA')
    w, h = im.size
    px = im.load()
    seen = bytearray(w*h)
    q = deque()
    def bg(x,y):
        r,g,b,a=px[x,y]
        return min(r,g,b) >= 232 and max(r,g,b)-min(r,g,b) <= 22
    # Flood only pale, neutral pixels connected to the image edge. Garment whites inside the silhouette stay intact.
    for x in range(w):
        for y in (0,h-1):
            if bg(x,y):
                idx=y*w+x
                if not seen[idx]: seen[idx]=1; q.append((x,y))
    for y in range(h):
        for x in (0,w-1):
            if bg(x,y):
                idx=y*w+x
                if not seen[idx]: seen[idx]=1; q.append((x,y))
    while q:
        x,y=q.popleft()
        for nx,ny in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if 0<=nx<w and 0<=ny<h:
                idx=ny*w+nx
                if not seen[idx] and bg(nx,ny):
                    seen[idx]=1; q.append((nx,ny))
    # Soften only edge pixels of the removed background to avoid a white fringe.
    count=sum(seen)
    for y in range(h):
        for x in range(w):
            if seen[y*w+x]:
                r,g,b,a=px[x,y]
                px[x,y]=(r,g,b,0)
    im.save(path, 'WEBP', quality=95, method=6)
    print(name, w, h, 'background pixels removed', count)
