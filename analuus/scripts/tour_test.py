import os
import asyncio
from playwright.async_api import async_playwright
U="file://" + os.path.join(os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "out", "Erakondade_valimislubaduste_dashboard.html")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1366,"height":850}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        await pg.goto(U); await pg.wait_for_timeout(900)
        print("tervitus nähtav:", await pg.is_visible("#welcome"))
        await pg.click("#welYes"); await pg.wait_for_timeout(300)
        for i in range(13):
            if not await pg.is_visible("#tourCard"): break
            t=await pg.inner_text("#tourTitle"); st=await pg.inner_text("#tourStep")
            hasdo=await pg.query_selector("#tourDo")
            if hasdo and i in (2,3):
                await pg.click("#tourDo"); await pg.wait_for_timeout(250)
                print("   pärast 'Näita mulle':", await pg.inner_text("#count"))
            if i in (0,4,9): await pg.screenshot(path=f"out/_tour{i}.png")
            if i==9 and hasdo:
                await pg.click("#tourDo"); await pg.wait_for_timeout(300)
                print("   detailvaade avatud:", await pg.evaluate("document.querySelector('#dlg').open"))
                await pg.click("#dlgClose"); await pg.wait_for_timeout(300)
                print("   õpetus jätkub:", await pg.inner_text("#tourStep"))
                t=await pg.inner_text("#tourTitle")
                await pg.click("#tourNext"); await pg.wait_for_timeout(200); continue
            print(st, "|", t)
            await pg.click("#tourNext"); await pg.wait_for_timeout(200)
        print("õpetus suletud:", not await pg.is_visible("#tourCard"))
        await pg.click("#glossBtn"); await pg.wait_for_timeout(200)
        print("sõnastik avatud:", await pg.evaluate("document.querySelector('#gloss').open"))
        await pg.screenshot(path="out/_gloss.png"); await pg.click("#glossClose")
        await pg.reload(); await pg.wait_for_timeout(900)
        print("tervitus pärast uuesti laadimist (peaks olema False):", await pg.is_visible("#welcome"))
        m=await b.new_page(viewport={"width":390,"height":800}); await m.goto(U); await m.wait_for_timeout(700)
        await m.click("#welYes"); await m.click("#tourNext"); await m.click("#tourNext"); await m.wait_for_timeout(300)
        await m.screenshot(path="out/_tour_mobile.png")
        print("vead:", errs)
        await b.close()
asyncio.run(main())
