from PIL import Image
from pathlib import Path
import shutil

root = Path(__file__).parent
inputs = Path(r'C:\Users\Naz\AppData\Local\hermes\cache\documents\native-inputs')
assets = root / 'assets'
assets.mkdir(exist_ok=True)
files = {
 'jet-black': inputs / 'c1d5af6013ea9f21336607071cf12dcad72ecdd685ab815a184b6928b08c5af8' / 'dashboard_20261210_172209_1492fcf4_image_18c4e7.png',
 'forest-green': inputs / 'f2d7bb65ffbd86e7c59a129bd74cae653cbdc395de97fbdf8d0c30b25ccf7677' / 'dashboard_20261210_172210_23edc8e3_image_8a4c3a.png',
 'terracotta-rust': inputs / 'fd7e4db09d466940f0ac69ff42b57da2d3ef695abac3ad23de581dc6cef7a4e6' / 'dashboard_20261210_172210_5f68397f_image_8ca7ba.png',
 'slate-navy': inputs / '50c3e6a00eec079bbc5b2596b16f4a627aa33e9e0decc11cdf4c168879da7b6f' / 'dashboard_20261210_172210_278a0ee1_image_829a0c.png',
 'cream-oatmeal': inputs / '0a97d91519ee035ef25cc699bae7828a82bf3b946ee84b1137817564ff0050be' / 'dashboard_20261210_172210_8241aaf8_image_276819.png',
}
for name, source in files.items():
    im = Image.open(source).convert('RGB')
    im.save(assets / f'{name}.webp', 'WEBP', quality=88, method=6)
# Olive Sage was not uploaded as an individual image. Preserve the full user-provided six-color sheet as an accurate reference option.
sheet = inputs / '924c87c9cd735c43d5ce1c6a9c19a699baa67b511716e930c27ba3c58a7a360c' / 'dashboard_20261210_172210_1165e014_image_082325.png'
Image.open(sheet).convert('RGB').save(assets / 'olive-sage-reference.webp', 'WEBP', quality=90, method=6)
