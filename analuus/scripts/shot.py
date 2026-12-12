import os
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for theme in ("light", "dark"):
            pg = await b.new_page(viewport={"width": 1400, "height": 1500})
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto("file://" + os.path.join(os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "out", "Erakondade_valimislubaduste_dashboard.html"))
            if theme == "dark": await pg.click("#theme")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(os.environ.get("AUDIT_BASE", os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "out", f"_shot_{theme}.png"))
            if theme == "light":
                await pg.fill("#q", "käibemaks"); await pg.wait_for_timeout(200)
                print("otsing käibemaks:", await pg.inner_text("#count"))
                await pg.click("#tbl tbody tr"); await pg.wait_for_timeout(200)
                print("dialog avatud:", await pg.evaluate("document.querySelector('#dlg').open"))
            print(theme, "vigu:", errs)
        await b.close()
asyncio.run(main())
