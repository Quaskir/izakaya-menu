# -*- coding: utf-8 -*-
"""Фото суши и роллов из «суши меню22.pdf» (исходные снимки внутри PDF) -> img/*.webp, 4:3, без увеличения сверх исходника.
Сначала: pdfimages -png "<суши меню22.pdf>" <папка>/i . Запуск: python3 photos_sushi.py <папка>"""
import sys, os
from PIL import Image
D = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../img/')
# имя: (номер картинки, центр x, центр y, ширина кадра) в долях; ширина 1 = весь снимок
P = {'chef_sushi_set':(3,.5,.5,1),'sashimi_salmon':(4,.5,.42,1),'sashimi_tuna':(5,.55,.5,1),'sashimi_eel':(6,.5,.5,1),'sashimi_scallop':(7,.5,.5,1),
 'sashimi_crab':(8,.5,.5,1),'nigiri_scallop':(9,.5,.55,1),'nigiri_crab':(10,.5,.55,1),'nigiri_shrimp':(13,.6,.5,1),'nigiri_salmon':(14,.5,.5,1),
 'nigiri_eel':(15,.5,.5,1),'nigiri_tuna':(16,.5,.55,1),'crispy_squid':(17,.5,.55,1),'katsu_sando':(18,.5,.5,1),
 'honey_shrimp':(20,.5,.47,.86),'tomyum_shrimp':(21,.5,.55,1),'gyoza':(22,.5,.45,1),'roll_california':(23,.55,.5,1),'roll_phil_hot':(24,.5,.6,1),
 'roll_spicy_tuna':(25,.24,.5,.475),'roll_spicy_salmon':(25,.76,.5,.475),'roll_chicken_don':(27,.5,.5,.74),'roll_phil_mango':(28,.765,.5,.47),
 'roll_philadelphia':(32,.5,.6,1),'roll_canada':(33,.235,.5,.465),'roll_tempura_crab':(36,.235,.5,.47),'roll_bonito':(40,.45,.48,.62),
 'roll_cal_eel':(43,.46,.46,.62),'roll_cal_salmon':(44,.53,.47,.62),'roll_veg':(45,.47,.47,.75),'maki_salmon':(46,.5,.48,1),'maki_eel':(47,.5,.5,1),
 'maki_cucumber':(48,.5,.48,1),'maki_avocado':(49,.5,.48,1),'sakura_tempura':(51,.5,.52,.74),'unagi_tempura':(52,.5,.5,1),
 'baked_crab_roll':(53,.5,.5,1),'baked_salmon_roll':(54,.5,.5,1),'baked_eel_roll':(55,.5,.5,1),'set_for_two':(56,.5,.5,1),'set_baked':(57,.5,.5,1),'set_spicy':(58,.5,.45,.9)}
def frame(im, cx, cy, fw):
    W, H = im.size; w = W * fw; h = w * .75
    if h > H: h = H; w = h / .75
    x = min(max(cx * W - w / 2, 0), W - w); y = min(max(cy * H - h / 2, 0), H - h)
    return im.crop((round(x), round(y), round(x + w), round(y + h)))
def save(im, n):
    if im.width > 1200: im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    im.save(f'{OUT}{n}.webp', quality=88, method=6)
for n, (k, cx, cy, fw) in P.items(): save(frame(Image.open(f'{D}/i-{k:03d}.png').convert('RGB'), cx, cy, fw), n)
a, b = (Image.open(f'{D}/i-{k:03d}.png').convert('RGB').crop((60, 110, 860, 410)) for k in (42, 41))  # «Дуэт»: два ролла друг под другом
c = Image.new('RGB', (800, 600)); c.paste(a, (0, 0)); c.paste(b, (0, 300)); save(c, 'roll_duet')
save(Image.open(f'{D}/i-019.png').convert('RGB'), 'snack_set')  # вертикальный: видны все три пиалы
print(len(P) + 2)
