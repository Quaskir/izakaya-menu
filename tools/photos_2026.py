# -*- coding: utf-8 -*-
"""Фото кухни из печатного меню 12.2026 -> img/*.webp 4:3, до 1200x900, без увеличения сверх исходника (блюдо вырезано маской PDF, фон — ткань из того же меню).
Сначала: pdfimages -png <меню_11.pdf> <папка>/x/i ; pdfimages -png <вкладыш.pdf> <папка>/xv/i ;
сырная тарелка — из июльского меню: pdfimages -png -f 11 -l 11 <меню.pdf> <папка>/xj/i
Запуск: python3 photos_2026.py <папка>. Число — номер картинки в pdfimages."""
import sys, os
from PIL import Image, ImageFilter
D = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../img/'); W, H = 800, 600
CUT = {'veal_ginger':6,'katsu_salad':8,'greek':13,'eggplant':17,'wood_mushroom':19,'caesar':24,'arugula':26,'pumpkin_pear':28,
 'seafood_saute':37,'wings':42,'enoki_wok':44,'enoki_fried':46,'kushiyaki':52,'pokeumbap':54,'ramen_chicken':59,'pho_bo':61,'tom_yum':64,'ramen_creamy':66,
 'tom_kha':71,'medallions_mushroom':76,'shrimp_curry':78,'gyoza_salmon':82,'bulgogi':86,'pampushki':88,'tomahawk':93,'ribeye_cheese':95,'bread_basket':98,
 'dorado_grill':101,'chahan_beef':107,'udon_shrimp':109,'udon_chicken':116,'mongolian':118,'zharovnya_shrimp':123,'zharovnya_chicken':125,
 'fried_ramen_beef':131,'kung_pao':133,'fish_grill_mix':138,'meat_grill_mix':140,'tiramisu':144,'napoleon':146,'banana_cake':151,'pavlova':158}
FULL = {'steak_salad':15,'crispy_shrimp_orange':51,'wonton_veal':81,'spicy_chicken':85,'dorado_parchment':103,'zharovnya_beef':127,
 'cascade_strawberry':143,'brownie':153,'japan_cheesecake':154,'pistachio_cake':160,'oreo_cheesecake':161}
BOX = {'pho_bo':(0,0,960,690),'bulgogi':(0,380,1057,1290),'fish_grill_mix':(60,120,754,700),'meat_grill_mix':(150,200,947,860)}
# вкладыш: страница, рамка в долях страницы (x0, y0, ширина), высота = 3/4 ширины
SPEC = {'sp_salmon_sesame':(0,.445,.172,.50),'sp_mandarin':(0,.0,.335,.53),'sp_mango_burrata':(0,.46,.515,.54),'sp_cucumbers':(0,.03,.69,.52),
 'sp_udon_cream':(2,.0,.185,.56),'sp_rice_cake':(2,.40,.375,.58),'sp_beef_rib':(2,.0,.50,.53),'sp_kimchi':(2,.33,.68,.48)}
def fit(im): return im.resize((1200, 900), Image.LANCZOS) if im.width > 1200 else im
def save(im, n): im.convert('RGB').save(f'{OUT}{n}.webp', quality=88, method=6)
BG = Image.open(f'{D}/x/i-003.png').convert('RGB'); bw, bh = BG.size
BG = BG.crop((0, int(bh*.52), bw, int(bh*.52)+int(bw*.75)))
def back(w, h): return BG.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(w/320)).point(lambda v: int(v*.85))
for n, k in {**CUT, 'cheese_plate':('xj',7)}.items():
    q, k = k if isinstance(k, tuple) else ('x', k)
    im = Image.open(f'{D}/{q}/i-{k:03d}.png').convert('RGB'); m = Image.open(f'{D}/{q}/i-{k+1:03d}.png').convert('L')
    if n in BOX: im = im.crop(BOX[n]); m = m.crop(BOX[n])
    hard = m.point(lambda v: 255 if v > 200 else 0); b = hard.getbbox(); im = im.crop(b); m = m.crop(b); hard = hard.crop(b); w, h = im.size
    edge = lambda box: sum(1 for v in hard.crop(box).getdata() if v) / max(1, (box[2]-box[0])*(box[3]-box[1]))
    # край, по которому блюдо обрезано в самом PDF, прижимаем к краю кадра
    L, R, T, B = edge((0,0,2,h)) > .22, edge((w-2,0,w,h)) > .22, edge((0,0,w,2)) > .22, edge((0,h-2,w,h)) > .22
    W, H = 800, 600
    s = min((W*(1 if L or R else .94))/w, (H*(1 if T or B else .93))/h)
    if L and R: s = W/w
    f = min(1.5, max(1, 1/s)); W, H, s = round(200*f)*4, round(200*f)*3, s*round(200*f)/200  # крупнее кадр, если хватает исходника
    im = im.resize((round(w*s), round(h*s)), Image.LANCZOS); m = m.resize(im.size, Image.LANCZOS); w, h = im.size
    x = 0 if L else W-w if R else (W-w)//2; y = 0 if T else H-h if B else (H-h)//2
    c = back(W, H); sh = Image.new('L', (W, H)); sh.paste(m, (x+4, y+12)); sh = sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v*.6))
    c.paste((12, 8, 6), (0, 0), sh); c.paste(im, (x, y), m); save(c, n)
    if L or R or T or B: print(n, 'край:', ''.join(q for q, f in zip('LRTB', (L,R,T,B)) if f))
for n, k in FULL.items():
    im = Image.open(f'{D}/x/i-{k:03d}.png').convert('RGB'); w, h = im.size
    cw, ch = (w, w*.75) if w*.75 <= h else (h/.75, h)
    im = im.crop((int((w-cw)/2), int((h-ch)/2), int((w+cw)/2), int((h+ch)/2))); save(fit(im), n)
for n, (p, x, y, w) in SPEC.items():
    im = Image.open(f'{D}/xv/i-{p:03d}.png').convert('RGB'); pw, ph = im.size
    a = (int(x*pw), int(y*ph)); q = int(w*pw); save(fit(im.crop((*a, a[0]+q, a[1]+int(q*.75)))), n)
