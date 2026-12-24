import sys; sys.argv=['x','test']
exec(open('/home/claude/shots/base.py').read())
LANG=sys.argv_lang if hasattr(sys,'argv_lang') else None
import os
def make(lang):
    C={'sr':{'15':'<b>20 нивоа</b>: шуме, рудник, пустињски храм, вулкан…','izb':'Изабери ниво и скупи <b>све звездице</b>','dn':'Нов <b>дневни изазов</b> сваки дан: +40 ◆','zm':'Последње поглавље: победи <b>Троглаву аждају</b>!'},
       'en':{'15':'<b>20 levels</b>: forests, a gold mine, a desert temple…','izb':'Pick a level and collect <b>all the stars</b>','dn':'A new <b>daily challenge</b> every day: +40 ◆','zm':'The final chapter: defeat the three-headed <b>Hydra</b>!'}}[lang]
    with sync_playwright() as p:
        b=p.chromium.launch()
        ctx=b.new_context(viewport={'width':1280,'height':720},device_scale_factor=1.5)
        ctx.add_init_script(f"""localStorage.setItem('ptv-jezik',JSON.stringify('{lang}'));localStorage.setItem('ptv-dan',JSON.stringify({{d:(d=>d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate())(new Date()),s:1}}));
          localStorage.setItem('ptv-napredak',JSON.stringify({{open:19,st:[3,3,2,3,3,2,3,1,2,3,2,1,3,2,3,2,3,1]}}));""")
        pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.route('http://g.local/**', lambda r: r.fulfill(status=200, content_type='text/html; charset=utf-8', body=doc))
        pg.goto('http://g.local/'); pg.wait_for_timeout(600)
        def snap(name,caption,top=False):
            pg.evaluate('()=>__R.adv(40)');pg.wait_for_timeout(500);pg.evaluate('()=>__R.adv(20)');pg.wait_for_timeout(300)
            cap(pg,caption,1,top);pg.wait_for_timeout(150)
            pg.screenshot(path=f'/home/claude/shots/{lang}-{name}.jpg',type='jpeg',quality=92);cap(pg,'',0)
        E=lambda c:pg.evaluate("c=>__R.ev(c)",c)
        pg.evaluate("()=>{__R.start([0,1,2,3]);}")
        pg.evaluate("()=>{__R.level(2,17,118);__R.ai(false);}");pg.evaluate("()=>__R.adv(60)");pg.wait_for_timeout(300);pg.evaluate("()=>__R.adv(60)")
        snap('20',C['15'])
        pg.add_style_tag(content='#cap.top{top:96px!important}')
        pg.evaluate("()=>{__R.start([0,1,2,3]);}")
        pg.evaluate("()=>{__R.level(3,19,241);__R.ai(false);}");pg.evaluate("()=>__R.adv(90)")
        snap("azdaja",C["zm"])
        print(lang,errs)
for l in ['sr','en']: make(l)
