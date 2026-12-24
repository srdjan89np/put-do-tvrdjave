import sys; sys.argv=['x','test']
exec(open('/home/claude/shots/base.py').read())
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1.5)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('http://g.local/**', lambda r: r.fulfill(status=200, content_type='text/html; charset=utf-8', body=doc))
    pg.goto('http://g.local/'); pg.wait_for_timeout(700)
    E=lambda c:pg.evaluate("c=>__R.ev(c)",c)
    import base64
    def grab(name):
        pg.evaluate("()=>{__R.ev('resize()');__R.adv(1)}");pg.wait_for_timeout(200)
        u=E("cv.toDataURL('image/jpeg',0.92)");open(name,'wb').write(base64.b64decode(u.split(',')[1]))
    # Troglava aždaja
    pg.evaluate("()=>{__R.start([0,1,2,3]);__R.level(1,19,241);__R.ai(false);__R.ev('hero.inv=99999;P().lives=9')}")
    for i in range(300):
        pg.evaluate("()=>__R.adv(2)")
        if E('lvl.fire.length')>=2 and E('lvl.boss.fireT')<20: break
    pg.evaluate("()=>__R.adv(8)");E('hero.inv=0;hero.x=(lvl.boss.x/T-5)*T;hero.face=1');pg.evaluate('()=>__R.adv(1)');grab('azdaja.jpg')
    # Čuvar hrama
    pg.evaluate("()=>{__R.level(2,17,10);__R.ev('hero.x=lvl.mini.x1+T*2;hero.inv=99999;lvl.mini.active=true')}")
    pg.evaluate("()=>__R.adv(70)");E('hero.inv=0');grab('hram.jpg')
    # Zlatni rudnik
    pg.evaluate("()=>{__R.level(0,16,57);__R.ai(false);__R.ev('hero.inv=99999')}")
    pg.evaluate("()=>__R.adv(150)");E('hero.inv=0');grab('rudnik.jpg')
    print(errs)
