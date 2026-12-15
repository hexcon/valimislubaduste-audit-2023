#!/usr/bin/env python3
"""Rakenduse otsast lõpuni testid (Playwright + Chrome/Chromium).
Käivitus repo juurkaustast: python3 tests/e2e.py   (brauseri tee: CHROME_PATH, vaikimisi Playwrighti Chromium)."""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME_PATH")
results = []


def check(name, ok, info=""):
    results.append((name, bool(ok)))
    print(("OK  " if ok else "VIGA"), name, info)


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=ROOT)
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/"


async def page_with_errors(browser, **kw):
    pg = await browser.new_page(**kw)
    pg.errors = []
    pg.on("pageerror", lambda e: pg.errors.append(str(e)))
    pg.on("console", lambda m: pg.errors.append(m.text) if m.type == "error" else None)
    return pg


async def main():
    srv, URL = serve()
    rows = json.load(open(os.path.join(ROOT, "assets/data/lubadused.json"), encoding="utf-8"))
    n_prog = sum(1 for r in rows if r["tyyp"] == "programm")
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else await p.chromium.launch()
        pg = await page_with_errors(b, viewport={"width": 1366, "height": 850}, accept_downloads=True)
        await pg.goto(URL)
        await pg.wait_for_selector("#app:not([hidden])")
        check("andmed laaditud ja rakendus nähtav", await pg.is_visible("#secTable"))
        check("vaikimisi ainult programmilubadused", await pg.inner_text("#count") == f"({n_prog} / {len(rows)})", await pg.inner_text("#count"))
        check("allalaadimiste nimekiri", await pg.locator("#dlList li").count() == 9)

        await pg.select_option("#fParty", "Isamaa")
        await pg.select_option("#fDom", "Pensionid")
        check("filtrid kirjutavad aadressi", "erakond=Isamaa" in pg.url and "valdkond=Pensionid" in pg.url, pg.url.split("#")[-1])
        shared = pg.url
        p2 = await page_with_errors(b)
        await p2.goto(shared); await p2.wait_for_selector("#app:not([hidden])")
        check("jagatud link taastab filtrid", await p2.input_value("#fParty") == "Isamaa" and await p2.input_value("#fDom") == "Pensionid")
        await p2.goto(URL + "#id=KESK-055"); await p2.reload(); await p2.wait_for_selector("#dlg[open]")
        check("otselink avab lubaduse", "KESK-055" in await p2.inner_text("#dlgBody"))
        await p2.close()

        await pg.click("#reset")
        check("lähtesta tühjendab filtrid", await pg.input_value("#fParty") == "" and "erakond=" not in pg.url)
        async with pg.expect_download() as dl:
            await pg.click("#csv")
        d = await dl.value
        path = await d.path()
        lines = open(path, encoding="utf-8-sig").read().count("\n")
        check("CSV eksport", lines == n_prog, f"{lines} rida")

        await pg.click("#tourBtn"); await pg.wait_for_selector("#tourCard", state="visible")
        seen, steps = [], 0
        while await pg.is_visible("#tourCard") and steps < 20:
            steps += 1
            seen.append(await pg.inner_text("#tourTitle"))
            if await pg.query_selector("#tourDo"):
                await pg.click("#tourDo"); await pg.wait_for_timeout(150)
                if await pg.evaluate("document.querySelector('#dlg').open"):
                    await pg.click("#dlgClose"); await pg.wait_for_timeout(150)
                    continue
            await pg.click("#tourNext"); await pg.wait_for_timeout(100)
        check("õpetus läbitud lõpuni", seen[-1] == "Valmis!" and not await pg.is_visible("#tourCard"), f"{len(seen)} vaadet")

        await pg.click("#glossBtn")
        check("sõnastik avaneb", await pg.evaluate("document.querySelector('#gloss').open"))
        await pg.click("#glossClose")
        await pg.click("#theme"); t1 = await pg.evaluate("document.documentElement.dataset.theme")
        await pg.reload(); await pg.wait_for_selector("#app:not([hidden])")
        check("teema jääb meelde", await pg.evaluate("document.documentElement.dataset.theme") == t1)
        check("tervitust ei näidata teist korda", not await pg.is_visible("#welcome"))
        check("konsoolivigu pole (võrguversioon)", not pg.errors, pg.errors[:3])
        await pg.screenshot(path=os.path.join(ROOT, "tests", "_desktop.png"))

        m = await page_with_errors(b, viewport={"width": 390, "height": 800})
        await m.goto(URL); await m.wait_for_selector("#app:not([hidden])")
        await m.click("#welYes"); await m.click("#tourNext"); await m.click("#tourNext"); await m.wait_for_timeout(200)
        await m.screenshot(path=os.path.join(ROOT, "tests", "_mobile.png"))
        check("mobiilivaade ilma vigadeta", not m.errors, m.errors[:3])

        off = await page_with_errors(b)
        await off.goto("file://" + os.path.join(ROOT, "failid", "valimislubadused_offline.html"))
        await off.wait_for_selector("#app:not([hidden])")
        check("võrguühenduseta versioon töötab failist", await off.inner_text("#count") == f"({n_prog} / {len(rows)})")
        hrefs = await off.eval_on_selector_all("#dlList a", "a => a.map(x => x.href)")
        check("võrguühenduseta versiooni lingid viitavad avalikule lehele", hrefs and all(h.startswith("https://hexcon.github.io/") for h in hrefs))
        check("konsoolivigu pole (võrguühenduseta)", not off.errors, off.errors[:3])

        log = json.load(open(os.path.join(ROOT, "assets/data/muudatused.json"), encoding="utf-8"))
        d = log[0]["kuupaev"].split("-")
        et = await page_with_errors(b)
        await et.goto(URL)
        await et.wait_for_selector("#app:not([hidden])")
        check("päises viimase uuenduse kuupäev", f"Seis {d[2]}.{d[1]}.{d[0]}" in await et.inner_text("#seis"), await et.inner_text("#seis"))
        check("muudatuste logi kuvatud", await et.locator("#logList > li").count() == len(log))

        en = await page_with_errors(b)
        await en.goto(URL + "en/")
        await en.wait_for_selector("#app:not([hidden])")
        check("ingliskeelne leht laeb andmed", await en.inner_text("#count") == f"({n_prog} / {len(rows)})")
        check("ingliskeelsed nimed ja kokkuvõtted", "Reform Party" in await en.inner_text("#fParty") and
              all(r.get("kokkuvote_en") for r in rows), "puudu: " + str(sum(1 for r in rows if not r.get("kokkuvote_en"))))
        check("ingliskeelne muudatuste logi", (await en.inner_text("#logList > li >> nth=0")).startswith(tuple("0123456789")))
        await en.click("#tbl tbody tr.row")
        dtext = await en.inner_text("#dlgBody")
        check("ingliskeelne detailvaade koos tõlgitud põhjendusega", "Copy link" in dtext and "Reasoning" in dtext and "not translated yet" not in dtext)
        await en.click("#dlgClose")
        hrefs = await en.eval_on_selector_all("#dlList a", "a => a.map(x => x.href)")
        check("ingliskeelse lehe failide lingid", hrefs and all("/failid/" in h and "/en/failid/" not in h for h in hrefs))
        check("konsoolivigu pole (inglise keel)", not en.errors, en.errors[:3])
        await b.close()
    srv.shutdown()
    failed = [n for n, ok in results if not ok]
    print(f"\n{len(results) - len(failed)}/{len(results)} testi läbis")
    sys.exit(1 if failed else 0)


asyncio.run(main())
