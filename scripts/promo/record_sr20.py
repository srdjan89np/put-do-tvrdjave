"""SRPSKI kratki promo (20 s) za verziju 4.1: 15 nivoa, izbor nivoa, dnevni izazov, Zmajevica.
Koristi pripremu iz record_sr.py (HOOK, natpisi). Snima kadrove u frames/."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
base = open(os.path.join(HERE, 'record_sr.py')).read().split('with sync_playwright() as p:')[0]
base = base.replace('1–4 ИГРАЧА · 10 НИВОА · ИГРА ПРЕКО БЛУТУТА', '15 НИВОА · ДНЕВНИ ИЗАЗОВ · 1–4 ИГРАЧА')
base = base.replace('localStorage.setItem("ptv-dan",JSON.stringify({d:"x",s:1}));',
  'localStorage.setItem("ptv-dan",JSON.stringify({d:"x",s:1}));localStorage.removeItem("ptv-izazov");'
  'localStorage.setItem("ptv-napredak",JSON.stringify({open:12,st:[3,3,2,3,3,2,3,1,2,3,2,1]}));')
exec(base)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('http://g.local/**', lambda r: r.fulfill(status=200, content_type='text/html; charset=utf-8', body=doc))
    pg.goto('http://g.local/'); pg.wait_for_timeout(500)
    # 1) naslov (1.5 s)
    run(pg, 45)
    # 2) Jesenja šuma (3 s)
    pg.evaluate("()=>{__R.start([0,1,2,3]);__R.level(1,10,4);__R.ai(true);}")
    run(pg, 90, caption='Нова верзија: <b>15 нивоа</b>!')
    # 3) montaža novih nivoa (3 x 1.5 s)
    cap_m = 'Мочвара, ледена пећина, <b>вулкан</b>…'
    montage = [(2, 11, 30), (0, 12, 20), (3, 13, 40)]
    n = 45; tot = n * len(montage)
    for k, (pi, lv, x) in enumerate(montage):
        pg.evaluate(f"()=>{{__R.level({pi},{lv},{x});__R.ai(true);}}")
        for i in range(n):
            pg.evaluate("()=>__R.adv(2)")
            t = k * n + i
            cap(pg, cap_m if t == 0 else None, max(0, min(1, t / 8, (tot - 1 - t) / 8)))
            shot(pg)
    cap(pg, '', 0)
    # 4) izbor nivoa (2.5 s)
    pg.evaluate("()=>{__R.ai(false);__R.ev('showTitle();chooseLevel(8)');}")
    run(pg, 75, caption='Изабери ниво и скупи <b>све звездице</b>', top=True)
    # 5) dnevni izazov (2.5 s)
    pg.evaluate("()=>{__R.ev('showTitle();showDaily()');}")
    run(pg, 75, caption='<b>Дневни изазов</b>: +40 ◆ сваки дан', top=True)
    pg.evaluate("()=>__R.hideCard()")
    # 6) Zmajevica (3.5 s)
    pg.evaluate("()=>{__R.start([0,1,2,3]);__R.level(3,14,232);__R.ai(false);__R.ev('hero.inv=999');}")
    def bk(i):
        if i in (10, 50, 90): pg.evaluate("()=>__R.walk(true)")
        if i in (25, 65): pg.evaluate("()=>{__R.walk(false);__R.swing()}")
    run(pg, 105, caption='Ново поглавље: победи <b>Змајевицу</b>!', keyfn=bk, top=True)
    pg.evaluate("()=>__R.walk(false)")
    # 7) završna kartica (2.5 s)
    pg.evaluate("()=>{document.getElementById('endc').style.display='flex';}")
    for i in range(75):
        pg.evaluate(f"()=>{{const e=document.getElementById('endc');e.style.opacity={min(1, i / 10)};e.querySelector('img').style.transform='scale({1 + 0.04 * min(1, i / 20)})';}}")
        shot(pg)
    print('frames', frame[0], 'errors', errs)
    b.close()
