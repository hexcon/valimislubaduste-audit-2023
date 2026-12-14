// Samm-sammuline õpetus lihtsas keeles ja tervitusaken esimesel külastusel.
import { $, storage } from "./util.js";

const SEEN_KEY = "tourSeen";
const sw = (i, t) => `<span class="dot" style="background:var(--s${i})"></span><span>${t}</span>`;

function steps(app) {
  return [
    { sel: null, t: "Tere tulemast!", x: "<p>See leht näitab, kas erakonnad tegid seda, mida nad 2023. aasta Riigikogu valimistel lubasid.</p><p>Vaatasime läbi 914 lubadust kuuelt erakonnalt. Iga lubaduse juures on kirjas, mis juhtus ja kust see info pärit on.</p><p>Vajuta <b>Edasi</b>. Õpetuse saad iga hetk kinni panna.</p>" },
    { sel: "#warn", t: "Loe seda kõigepealt", x: "<p>Erakondi ei saa lihtsalt protsentide järgi pingeritta panna.</p><p>Valitsuses olnud erakond saab oma lubadusi ise ellu viia. Opositsioonis olev erakond ei saa, sest tal pole Riigikogus piisavalt hääli.</p>" },
    { sel: "#filters", t: "Vali, mida näha tahad", x: "<p>Siin saad valida ühe erakonna, ühe teema (näiteks pensionid) või ühe tulemuse. Kõik graafikud ja tabelid muutuvad kohe.</p><p>Vajuta <b>Näita mulle</b>, ja ma valin teemaks „Pensionid”.</p>",
      act: "Näita mulle", run: () => app.setFilters({ dom: "Pensionid" }) },
    { sel: "#q", t: "Otsi sõna järgi", x: "<p>Kirjuta siia sõna, näiteks <b>käibemaks</b> või <b>lastetoetus</b>. Alles jäävad ainult need lubadused, kus see sõna on.</p>",
      act: "Näita mulle", run: () => app.setFilters({ dom: "", q: "käibemaks" }) },
    { sel: "#secStack", t: "Mis lubadustest sai?", pre: () => app.setFilters({ q: "", dom: "" }),
      x: "<p>Iga rida on üks erakond. Mida pikem värviline tükk, seda rohkem selliseid lubadusi.</p><div class='swatches'>" +
        sw(1, "Roheline: tehtud") + sw(2, "Kollane: osaliselt tehtud") + sw(3, "Sinine: töös") + sw(4, "Punane: ei tehtud, aeg läbi") +
        sw(5, "Must: erakond tegi ise vastupidist") + sw(6, "Oranž: aega on veel") + sw(7, "Hall: ei saanud kontrollida") +
        "</div><p>Vii hiir värvilise tüki peale, et näha täpset arvu.</p>" },
    { sel: "#secRates", t: "Erakondade tulemus protsentides", x: "<p>Mida pikem tulp, seda rohkem lubadusi täitus.</p><p>Ülevalt saad valida, mida mõõta. <b>Järjepidevus</b> näitab, kas erakond ise käitus lubaduse järgi, näiteks kuidas ta hääletas.</p><p>All olev <b>„Kuidas see on arvutatud?”</b> näitab iga erakonna arvutust samm-sammult.</p>" },
    { sel: "#secSummary", t: "Sama info numbritena", x: "<p>Siin on iga erakonna kohta täpsed arvud: mitu lubadust täideti, mitu jäi täitmata ja nii edasi.</p><p>Viimane veerg <b>Katvus</b> näitab, kui suure osa erakonna lubadustest me läbi vaatasime.</p>" },
    { sel: "#secHeat", t: "Teemade kaupa", x: "<p>Mida tumedam sinine, seda rohkem lubadusi selles teemas täitus.</p><p>Sulgudes on, mitu lubadust selles teemas hinnata sai. Kui see arv on väike (1 või 2), ära tee sellest suuri järeldusi.</p>" },
    { sel: "#secCmp", t: "Pane kaks erakonda kõrvuti", x: "<p>Vali kaks erakonda ja vaata nende tulemusi kõrvuti.</p><p>All on ka kirjas, kui suure osa ajast erakond oli valitsuses.</p>" },
    { sel: "#secTable", t: "Kõik lubadused ükshaaval", x: "<p>Siin on iga lubadus eraldi. Klõpsa real, et näha täpsemalt: mida lubati, mis juhtus ja kust info pärit on.</p><p>Vajuta <b>Näita mulle</b>, ja ma avan ühe lubaduse.</p>",
      act: "Näita mulle", run: (tour) => tour.pauseFor(() => app.openFirstPromise()) },
    { sel: "#csv", t: "Laadi andmed alla", x: "<p>See nupp laadib praegu nähtavad lubadused alla failina, mille saad avada Excelis.</p>" },
    { sel: "#downloads", t: "Tahad rohkem lugeda?", x: "<p>Lehe lõpus saad alla laadida täieliku raporti (PDF), Exceli tabeli ja Riigikogu hääletused.</p><p>Kõige lihtsam on alustada PDF-raportist. Selle nupu leiad ka lehe ülaosast: <b>Lae alla</b>.</p>" },
    { sel: "#glossBtn", t: "Ei tea, mida mõni sõna tähendab?", x: "<p>Vajuta <b>Sõnastik</b>. Seal on kõik lehe sõnad lihtsalt lahti seletatud.</p>" },
    { sel: "#tourBtn", t: "Valmis!", x: "<p>Nüüd oskad lehte kasutada.</p><p>Õpetuse saad alati uuesti avada nupust <b>Kuidas lehte kasutada?</b></p>" },
  ];
}

export function initTour(app) {
  const STEPS = steps(app);
  const hi = $("#tourHi"), card = $("#tourCard");
  let i = 0;
  const visible = () => card.style.display === "block";

  function place() {
    const st = STEPS[i];
    const el = st.sel && document.querySelector(st.sel);
    const vw = innerWidth, vh = innerHeight;
    const cw = card.offsetWidth, ch = card.offsetHeight;
    hi.style.display = "block";
    if (!el) {
      Object.assign(hi.style, { left: vw / 2 + "px", top: vh / 2 + "px", width: "0px", height: "0px" });
      card.style.left = Math.max(12, (vw - cw) / 2) + "px";
      card.style.top = Math.max(12, (vh - ch) / 2) + "px";
      return;
    }
    const r = el.getBoundingClientRect(), pad = 6, vt = Math.max(r.top, 8);
    Object.assign(hi.style, {
      left: r.left - pad + "px", top: r.top - pad + "px",
      width: r.width + 2 * pad + "px", height: Math.min(r.height, vh - 20) + 2 * pad + "px",
    });
    let top, left;
    if (r.bottom + 14 + ch <= vh - 8) { top = r.bottom + 14; left = Math.min(Math.max(12, r.left), vw - cw - 12); }
    else if (r.top - ch - 14 >= 8) { top = r.top - ch - 14; left = Math.min(Math.max(12, r.left), vw - cw - 12); }
    else if (r.right + 14 + cw <= vw - 8) { left = r.right + 14; top = Math.min(Math.max(8, vt), vh - ch - 8); }
    else if (r.left - cw - 14 >= 8) { left = r.left - cw - 14; top = Math.min(Math.max(8, vt), vh - ch - 8); }
    else { left = Math.max(12, vw - cw - 16); top = Math.max(8, vh - ch - 12); }
    card.style.left = left + "px";
    card.style.top = top + "px";
  }

  function show() {
    const st = STEPS[i];
    if (st.pre) st.pre();
    $("#tourTitle").textContent = st.t;
    $("#tourText").innerHTML = st.x + (st.act ? `<button class="tdo" id="tourDo" type="button">${st.act}</button>` : "");
    $("#tourStep").textContent = `Samm ${i + 1} / ${STEPS.length}`;
    $("#tourDots").innerHTML = STEPS.map((_, k) => `<span class="${k === i ? "on" : ""}"></span>`).join("");
    $("#tourPrev").disabled = i === 0;
    $("#tourNext").textContent = i === STEPS.length - 1 ? "Lõpeta" : "Edasi";
    if (st.act) $("#tourDo").onclick = () => { st.run(api); setTimeout(place, 60); };
    const el = st.sel && document.querySelector(st.sel);
    if (el) el.scrollIntoView({ block: "center", behavior: "auto" });
    card.style.display = "block";
    requestAnimationFrame(place);
    $("#tourNext").focus();
  }

  function start(k = 0) { $("#welcome").style.display = "none"; i = k; show(); storage.set(SEEN_KEY, "1"); }
  function end() { card.style.display = "none"; hi.style.display = "none"; }

  // Peidab õpetuse, laseb kasutajal dialoogi vaadata ja jätkab järgmisest sammust, kui dialoog suletakse.
  const api = {
    pauseFor(openDialog) {
      const resumeAt = i + 1;
      end();
      const dlg = openDialog();
      if (dlg) dlg.addEventListener("close", () => start(resumeAt), { once: true });
    },
  };

  $("#tourBtn").addEventListener("click", () => start(0));
  $("#tourNext").addEventListener("click", () => (i < STEPS.length - 1 ? (i++, show()) : end()));
  $("#tourPrev").addEventListener("click", () => { if (i > 0) { i--; show(); } });
  $("#tourClose").addEventListener("click", end);
  addEventListener("resize", () => visible() && place());
  addEventListener("scroll", () => visible() && place(), { passive: true });
  addEventListener("keydown", (e) => {
    if (!visible()) return;
    if (e.key === "Escape") end();
    else if (e.key === "ArrowRight") $("#tourNext").click();
    else if (e.key === "ArrowLeft") $("#tourPrev").click();
  });
  $("#welYes").addEventListener("click", () => start(0));
  $("#welNo").addEventListener("click", () => { $("#welcome").style.display = "none"; storage.set(SEEN_KEY, "1"); });
  if (storage.get(SEEN_KEY) !== "1") setTimeout(() => { $("#welcome").style.display = "block"; }, 600);
}
