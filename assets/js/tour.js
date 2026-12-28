// Samm-sammuline õpetus lihtsas keeles ja tervitusaken esimesel külastusel.
import { $, storage } from "./util.js";
import { isEn, T } from "./i18n.js";

const SEEN_KEY = "tourSeen";
const sw = (i, t) => `<span class="dot" style="background:var(--s${i})"></span><span>${t}</span>`;

function stepsEt(app) {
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
    { sel: "#downloads", t: "Tahad rohkem lugeda?", x: "<p>Lehe lõpus saad alla laadida täieliku raporti (PDF), Exceli tabeli ja Riigikogu hääletused.</p><p>Kõige lihtsam on alustada PDF-raportist. Selle nupu leiad ka lehe ülaosast: <b>Lae alla</b>.</p><p>Allpool olev <b>Muudatuste logi</b> näitab, mida ja millal uuendati.</p>" },
    { sel: "#glossBtn", t: "Ei tea, mida mõni sõna tähendab?", pre: () => app.showTab(""), x: "<p>Vajuta <b>Sõnastik</b>. Seal on kõik lehe sõnad lihtsalt lahti seletatud.</p>" },
    { sel: "#tabs", t: "Mida lubatakse 2027. aastal?", pre: () => app.showTab("2027"),
      x: "<p>Teisel lehel <b>Lubadused 2027</b> on kirjas, mida erakonnad lubavad 2027. aasta valimistel.</p><p>Iga lubaduse juures näed, kas sama erakond on seda varem lubanud ja kui tõenäoliselt see tehtud saab.</p>" },
    { sel: "#tourBtn", t: "Valmis!", pre: () => app.showTab(""), x: "<p>Nüüd oskad lehte kasutada.</p><p>Õpetuse saad alati uuesti avada nupust <b>Kuidas lehte kasutada?</b></p>" },
  ];
}

function stepsEn(app) {
  return [
    { sel: null, t: "Welcome!", x: "<p>This page shows whether Estonia's political parties did what they promised in the 2023 Riigikogu (parliament) election.</p><p>We went through 914 promises from six parties. Each promise says what happened and where the information comes from.</p><p>Press <b>Next</b>. You can close the tutorial at any time.</p>" },
    { sel: "#warn", t: "Read this first", x: "<p>You cannot simply rank the parties by their percentages.</p><p>A party in government can carry out its own promises. A party in opposition cannot, because it does not have enough votes in the Riigikogu.</p>" },
    { sel: "#filters", t: "Choose what you want to see", x: "<p>Here you can pick one party, one topic (for example pensions) or one outcome. All charts and tables change at once.</p><p>Press <b>Show me</b> and I will choose the topic “Pensions”.</p>",
      act: "Show me", run: () => app.setFilters({ dom: "Pensionid" }) },
    { sel: "#q", t: "Search by word", x: "<p>Type a word here, for example <b>VAT</b> or <b>pension</b>. Only the promises containing that word remain. You can search in English or Estonian.</p>",
      act: "Show me", run: () => app.setFilters({ dom: "", q: "VAT" }) },
    { sel: "#secStack", t: "What became of the promises?", pre: () => app.setFilters({ q: "", dom: "" }),
      x: "<p>Each row is one party. The longer a coloured block, the more promises of that kind.</p><div class='swatches'>" +
        sw(1, "Green: done") + sw(2, "Yellow: partly done") + sw(3, "Blue: in progress") + sw(4, "Red: not done, time is up") +
        sw(5, "Black: the party itself did the opposite") + sw(6, "Orange: there is still time") + sw(7, "Grey: could not be verified") +
        "</div><p>Hover over a coloured block to see the exact number.</p>" },
    { sel: "#secRates", t: "Party results in percent", x: "<p>The longer the bar, the more promises were kept.</p><p>Above, you can choose what to measure. <b>Consistency</b> shows whether the party itself acted on its promise, for example how it voted.</p><p><b>“How is this calculated?”</b> below shows each party's calculation step by step.</p>" },
    { sel: "#secSummary", t: "The same in numbers", x: "<p>Exact figures for each party: how many promises were kept, how many were not, and so on.</p><p>The last column, <b>Coverage</b>, shows how much of the party's programme we reviewed.</p>" },
    { sel: "#secHeat", t: "By topic", x: "<p>The darker the blue, the more promises in that topic were kept.</p><p>The number in brackets shows how many promises in that topic could be assessed. If it is small (1 or 2), do not draw big conclusions.</p>" },
    { sel: "#secCmp", t: "Put two parties side by side", x: "<p>Choose two parties and compare their results.</p><p>It also shows how much of the period each party spent in government.</p>" },
    { sel: "#secTable", t: "All promises one by one", x: "<p>Every promise is listed here. Click a row for details: what was promised, what happened and where the information comes from.</p><p>Press <b>Show me</b> and I will open one promise.</p>",
      act: "Show me", run: (tour) => tour.pauseFor(() => app.openFirstPromise()) },
    { sel: "#csv", t: "Download the data", x: "<p>This button downloads the promises you see now as a file you can open in Excel.</p>" },
    { sel: "#downloads", t: "Want to read more?", x: "<p>At the bottom of the page you can download the full report (PDF, in Estonian), the Excel workbook and the Riigikogu votes.</p><p>The <b>Changelog</b> below shows what was updated and when.</p>" },
    { sel: "#glossBtn", t: "Not sure what a word means?", pre: () => app.showTab(""), x: "<p>Press <b>Glossary</b>. It explains every term on the page in plain words.</p>" },
    { sel: "#tabs", t: "What do they promise for 2027?", pre: () => app.showTab("2027"),
      x: "<p>The second page, <b>Promises 2027</b>, lists what the parties promise for the 2027 election.</p><p>For each promise you see whether the same party promised it before and how likely it is to be done.</p>" },
    { sel: "#tourBtn", t: "Done!", pre: () => app.showTab(""), x: "<p>Now you know how to use the page.</p><p>You can open the tutorial again at any time with <b>How to use this page?</b></p>" },
  ];
}

export function initTour(app) {
  const STEPS = isEn ? stepsEn(app) : stepsEt(app);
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
    $("#tourStep").textContent = T.tourStep(i + 1, STEPS.length);
    $("#tourDots").innerHTML = STEPS.map((_, k) => `<span class="${k === i ? "on" : ""}"></span>`).join("");
    $("#tourPrev").disabled = i === 0;
    $("#tourNext").textContent = i === STEPS.length - 1 ? T.tourEnd : T.tourNext;
    if (st.act) $("#tourDo").onclick = () => { st.run(api); setTimeout(place, 60); };
    const el = st.sel && document.querySelector(st.sel);
    if (el) el.scrollIntoView({ block: "center", behavior: "auto" });
    card.style.display = "block";
    requestAnimationFrame(place);
    $("#tourNext").focus();
  }

  function start(k = 0) { app.showTab(""); $("#welcome").style.display = "none"; i = k; show(); storage.set(SEEN_KEY, "1"); }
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
