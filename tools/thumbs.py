# -*- coding: utf-8 -*-
"""Маленькие квадратные копии фото для списка: img/*.webp -> img/s/*.webp (400x400). Запускать после любой замены фото."""
import glob, os
from PIL import Image, ImageOps
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../img/'); os.makedirs(D + 's', exist_ok=True)
src = {os.path.basename(f) for f in glob.glob(D + '*.webp')}
for f in src: ImageOps.fit(Image.open(D + f).convert('RGB'), (400, 400), Image.LANCZOS).save(D + 's/' + f, quality=82, method=6)
for f in glob.glob(D + 's/*.webp'):
    if os.path.basename(f) not in src: os.remove(f)
print(len(src))
