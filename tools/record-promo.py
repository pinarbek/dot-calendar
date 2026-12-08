import asyncio, json, pathlib, time
from playwright.async_api import async_playwright

BASE = pathlib.Path("/Users/pinarbek/Desktop/Capcut_2026/dot-calendar-video")
OUT = BASE/"raw4"
URL = "https://pinarbek.github.io/dot-calendar/"
W, H = 1080, 1440

# one woman's December. Each beat is as long as its line will be.
BEAT = {"01":2.0,"02":3.0,"03":2.2,"04":2.6,"05":3.6,"06":2.8,
        "07":2.4,"08":2.6,"09":2.8,"10":2.2,"11":3.2,"12":2.2}

SEED = "localStorage.setItem('desklife-cal-v1', %s)" % json.dumps(json.dumps(
    {"notes":{},"weekStart":1,"country":"CAT","lang":"tr","theme":"dark","fired":{}}))

CHROME = """
const s=document.createElement('style');
s.textContent=`#cur{position:fixed;z-index:99999;width:36px;height:36px;margin:-18px 0 0 -18px;
 border-radius:50%;border:3px solid var(--ink);background:#ffffff26;opacity:0;
 transition:opacity .25s;pointer-events:none}
 #cur.on{opacity:.95} #cur.press{transform:scale(.7);background:var(--today);border-color:var(--today)}
 /* a gentle push-in when the editor opens, so the palette is readable */
 .dlg{transition:transform .55s cubic-bezier(.22,.9,.3,1)}
 body.push .dlg{transform:scale(1.22)}`;
document.head.appendChild(s);
const u=document.createElement('div');u.id='cur';document.body.appendChild(u);
window.__cur=(x,y,show)=>{const e=document.getElementById('cur');
  e.style.left=x+'px';e.style.top=y+'px';e.classList.toggle('on',show!==false)};
window.__press=p=>document.getElementById('cur').classList.toggle('press',p);
window.__push=p=>document.body.classList.toggle('push',p);
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width":W,"height":H}, timezone_id="Europe/Madrid",
                                  locale="tr-TR", record_video_dir=str(OUT),
                                  record_video_size={"width":W,"height":H})
        t_rec = time.time()
        pg = await ctx.new_page()
        mark = [0.0]
        async def cur(x,y,show=True): await pg.evaluate("a=>window.__cur(a[0],a[1],a[2])",[x,y,show])
        async def press(v): await pg.evaluate("v=>window.__press(v)",v)
        async def push(v): await pg.evaluate("v=>window.__push(v)",v)
        async def glide(x,y,steps=16):
            await pg.mouse.move(x,y,steps=steps); await cur(x,y)
        async def tap(x,y):
            await press(True); await pg.mouse.click(x,y); await pg.wait_for_timeout(130); await press(False)
        async def el(sel):
            r = await (await pg.query_selector(sel)).bounding_box()
            return r["x"]+r["width"]/2, r["y"]+r["height"]/2
        def beat(k): mark[0]=time.time()
        async def hold(k):
            left = BEAT[k]-(time.time()-mark[0])
            if left>0: await pg.wait_for_timeout(int(left*1000))
            else: print(f"   ! {k} {abs(left):.1f} sn tasti")
        async def write(day, text, cat=None, when=None, personal=False):
            x,y = await el(f'[data-k="{day}"]')
            await glide(x,y,12); await tap(x,y); await cur(0,0,False)
            await pg.wait_for_timeout(180); await push(True); await pg.wait_for_timeout(420)
            for ch in text: await pg.type("#nText", ch, delay=34)
            if personal: await pg.click('#cats [data-cat=""]')
            if cat: await pg.click(f'#cats [data-cat="{cat}"]')
            if when:
                if not await pg.is_checked("#rOn"): await pg.check("#rOn")
                await pg.wait_for_timeout(150); await pg.fill("#rTime", when)
        async def close():
            await pg.click("#nDone"); await push(False); await pg.wait_for_timeout(450)

        await pg.goto(URL, wait_until="networkidle"); await pg.evaluate(SEED)
        await pg.goto(URL+"#december-2026"); await pg.reload(); await pg.wait_for_timeout(1700)
        while await pg.is_visible("#ovRem"): await pg.click("#remOk"); await pg.wait_for_timeout(250)
        await pg.evaluate(CHROME)

        t_start = time.time()
        beat("01"); await hold("01")                                   # the month, settling in

        beat("02"); await write("2026-12-07","Erol'un doğum günü")     # a birthday
        await hold("02")

        beat("03")                                                     # the palette, properly shown
        dots = await pg.query_selector_all("#dots button")
        for i in (7, 10, 2):
            d = await dots[i].bounding_box()
            dx,dy = d["x"]+d["width"]/2, d["y"]+d["height"]/2
            await glide(dx,dy,8); await tap(dx,dy); await pg.wait_for_timeout(330)
        await cur(0,0,False); await close()
        await hold("03")

        beat("04"); await write("2026-12-09","Edenred toplantı","work","11:00")
        await hold("04")

        beat("05")                                                     # a second note, same day
        ax,ay = await el("#nAdd"); await glide(ax,ay,10); await tap(ax,ay); await cur(0,0,False)
        await pg.wait_for_timeout(350)
        for ch in "Öğle yemeği": await pg.type("#nText", ch, delay=34)
        await pg.click('#cats [data-cat="meeting"]')
        if not await pg.is_checked("#rOn"): await pg.check("#rOn")
        await pg.wait_for_timeout(120); await pg.fill("#rTime","13:00")
        await close()
        await hold("05")

        beat("06"); await write("2026-12-12","Kızlarla sinema","birthday","20:30")
        await close(); await hold("06")

        beat("07")                                                     # the meeting moves
        sx,sy = await el('[data-k="2026-12-09"]'); tx,ty = await el('[data-k="2026-12-10"]')
        await cur(sx-170,sy-130); await pg.wait_for_timeout(150)
        await glide(sx,sy,14); await pg.wait_for_timeout(240)
        await press(True); await pg.mouse.down(); await pg.wait_for_timeout(260)
        for i in range(1,19):
            mx = sx+(tx-sx)*i/18; my = sy+(ty-sy)*i/18
            await pg.mouse.move(mx,my); await cur(mx,my); await pg.wait_for_timeout(30)
        await pg.wait_for_timeout(330); await pg.mouse.up(); await press(False); await cur(0,0,False)
        await pg.wait_for_timeout(250)
        n9 = await pg.evaluate("JSON.parse(localStorage.getItem('desklife-cal-v1')).notes")
        print("   07: 9'da", [x["t"] for x in n9.get("2026-12-09",[])],
              "| 10'da", [x["t"] for x in n9.get("2026-12-10",[])])
        await hold("07")

        beat("08")                                                     # and its hour changes
        x,y = await el('[data-k="2026-12-10"]'); await glide(x,y,10); await tap(x,y)
        await cur(0,0,False); await pg.wait_for_timeout(150); await push(True)
        await pg.wait_for_timeout(480)
        moved = await pg.evaluate("JSON.parse(localStorage.getItem('desklife-cal-v1')).notes['2026-12-10']")
        print("   08: 10 Aralik'ta", (moved or [{}])[0].get("t","BOS"))
        if not await pg.is_checked("#rOn"): await pg.check("#rOn")
        await pg.wait_for_timeout(200); await pg.fill("#rTime","10:00")
        await pg.wait_for_timeout(500); await close()
        await hold("08")

        beat("09")                                                     # a reminder, on today's month
        await pg.evaluate("localStorage.setItem('desklife-cal-v1', %s)" % json.dumps(json.dumps(
            {"notes":{"2026-11-30":[{"id":"rr","t":"Erol'u ara","c":-1,"cat":"meeting","r":"00:05"}]},
             "weekStart":1,"country":"CAT","lang":"tr","theme":"dark","fired":{}})))
        await pg.goto(URL+"#november-2026"); await pg.reload()
        await pg.wait_for_selector("#ovRem", state="visible", timeout=8000)
        await hold("09")

        # put December back, with the week we just built
        await pg.evaluate("localStorage.setItem('desklife-cal-v1', %s)" % json.dumps(json.dumps(
            {"notes":{"2026-12-07":[{"id":"a","t":"Erol'un doğum günü","c":2,"cat":""}],
                      "2026-12-09":[{"id":"c","t":"Öğle yemeği","c":-1,"cat":"meeting","r":"13:00"}],
                      "2026-12-10":[{"id":"b","t":"Edenred toplantı","c":-1,"cat":"work","r":"10:00"}],
                      "2026-12-12":[{"id":"d","t":"Kızlarla sinema","c":-1,"cat":"birthday","r":"20:30"}]},
             "weekStart":1,"country":"CAT","lang":"tr","theme":"dark","fired":{"rr":"x"}})))
        await pg.goto(URL+"#december-2026"); await pg.reload(); await pg.wait_for_timeout(1100)
        await pg.evaluate(CHROME)

        beat("10")                                                     # the whole month, listed
        lx,ly = await el("#bList"); await glide(lx,ly,10); await tap(lx,ly); await cur(0,0,False)
        await hold("10")

        beat("11")                                                     # night, then day
        await pg.click("#lDone"); await pg.wait_for_timeout(260)
        await pg.click("#bTheme"); await pg.wait_for_timeout(1850)
        await pg.click("#bTheme")
        await hold("11")

        beat("12"); await hold("12")                                   # rest on the colours
        await pg.wait_for_timeout(300)

        path = await pg.video.path(); await ctx.close(); await b.close()
        print("ham:", path, "| hedef", round(sum(BEAT.values()),1), "sn")
        print("KIRP:", round(t_start - t_rec, 2))

asyncio.run(main())
