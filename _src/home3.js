/* Body of the 2027 homepage. build.js puts it between the navigation and the footer of template.html,
   for every locale that has a block in i18n/home3.json. Locales without one keep the old page. */
const SHOT = { monitor: [1124, 843], report: [1118, 838], workspace: [1118, 838], sources: [1068, 801] };
// What goes with each item of the copy, in its order: pictures, screens, engines, links. i18n/home3.json holds words only.
const MOMENTS = ['sourcing', 'store', 'team'];
const STEPS = ['monitor', 'report', 'workspace', 'sources'];
const GROUPS = [['perplexity', 'aio'], ['claude'], ['chatgpt', 'gemini']];
// The first four T1 sources of the public Vietnam list, December 2026 edition (app.memecmo.ai/sources/vietnam).
const MEDIA = [['facebook.com', 26.6], ['youtube.com', 6.3], ['dantri.com.vn', 5.0], ['vnexpress.net', 3.1]];
const UPDATED = '2027-01-02';
const WHO = [['brand', 'pricing'], ['agency', '#contact'], ['systems', 'mcp']];
module.exports = function home3({ c, d, engines, href, faqIds, form, esc, lang }) {
  const qwin = (q) => `<div class="qwin"><div class="win-bar"><i></i><b>${c.ask}</b></div><p>${q}</p></div>`;
  const img = (n, w, h, cls = 'h3-img', extra = 'loading="lazy"') => `<img class="${cls}" src="/scenes/${n}.webp" width="${w}" height="${h}" alt="" ${extra}>`;
  const mac = (inner) => `<div class="mac"><div class="mac-bar"><span class="dots"><i></i></span><span class="mac-title">memecmo.ai</span></div><div class="mac-screen">${inner}</div></div>`;
  const shot = (k, alt, cls = '') => `<img src="/shots/home-${k}.webp" width="${SHOT[k][0]}" height="${SHOT[k][1]}" alt="${esc(alt)}" loading="lazy"${cls}>`;
  const chip = (id) => { const [name, color, svg] = engines[id]; return `<span class="eng-chip"><i style="background:${color}">${svg}</i>${id === 'aio' ? d.hero2.aio : name}</span>`; };
  const engine = (id) => { const [name, color, svg] = engines[id]; return `<span class="engine"><i style="background:${color}">${svg}</i>${id === 'aio' ? d.hero2.aio : name}</span>`; };
  const faq = (i) => { const it = d.faq.items[i]; return `<details class="faq-item"><summary><h3>${it.q}</h3></summary><div class="faq-a">${it.a}</div></details>`; };
  const rest = d.faq.items.map((_, i) => i).filter((i) => !faqIds.includes(i));
  const pct = (n) => (['vi', 'id'].includes(lang) ? String(n).replace('.', ',') : n) + '%';
  const geoVn = lang === 'vi' ? '/vi/geo-viet-nam/' : lang.startsWith('zh') ? '/zh/geo-vietnam/' : '/geo-vietnam/';
  const to = (k) => (k.startsWith('#') ? k : href(k));
  return `<header class="h3-hero" id="hero">
  <div class="wrap">
    <div>
      <h1>${c.h1}</h1>
      <p class="h3-def">${c.defn}</p>
      <p class="h3-p">${c.lead}</p>
      ${form}
      <div class="h3-eng">${['chatgpt', 'gemini', 'perplexity', 'claude', 'aio'].map(engine).join('')}</div>
    </div>
    <div class="h3-photo">${img('hero', 1100, 1375, '', 'fetchpriority="high"')}${qwin(c.hero_q)}</div>
  </div>
</header>

<section class="h3-sec h3-pain" id="pains">
  <div class="wrap">
    <h2 class="h3-t">${c.pain_h}</h2>
    <div class="pain-g">
${c.pains.map(([q, a]) => `      <div><h3>${q}</h3><p>${a}</p></div>`).join('\n')}
    </div>
  </div>
</section>

<section class="h3-sec h3-facts" id="facts">
  <div class="wrap">
    <h2 class="h3-t">${c.fact_h}</h2>
    <div class="fact-row">
      <div class="fact"><b>${pct(12)}</b><p>${c.fact_a}</p></div>
      <div class="fact"><b>${pct(1.5)}</b><p>${c.fact_b}</p></div>
    </div>
    <p class="fact-src">${c.fact_src}</p>
    <a class="h3-link" href="${geoVn}">${c.fact_link}</a>
  </div>
</section>

<section class="h3-sec" id="moments">
  <div class="wrap">
    <h2 class="h3-t">${c.scene_h}</h2>
    <div class="mom">
${c.scenes.map(([t, q, p], i) => `      <figure><div class="ph">${img(MOMENTS[i], 1200, i ? 800 : 1500)}</div>${qwin(q)}<figcaption><b style="color:var(--ink)">${t}</b><br>${p}</figcaption></figure>`).join('\n')}
    </div>
    <p class="h3-note">${c.scene_note}</p>
  </div>
</section>

<section class="h3-sec h3-how" id="measure">
  <div class="wrap">
    <h2 class="h3-t">${c.how_h}</h2>
    <p class="h3-p">${c.how_lead}</p>
    <div class="how">
      <div>
${c.steps.map(([s, t, p, g], i) => `        <div class="how-step" data-shot="${STEPS[i]}"><span class="k">${s}</span><h3>${t}</h3><p>${p}</p><p class="get"><b>${c.get}</b>${g}</p>${mac(shot(STEPS[i], `MemeCMO: ${t}`))}</div>`).join('\n')}
        <a class="btn-primary mc-bloom" style="background:var(--brand-press)" href="https://app.memecmo.ai/demo">${c.demo}</a>
      </div>
      <div class="how-pane" aria-hidden="true">${mac(STEPS.map((k, i) => shot(k, '', ` data-shot="${k}"${i ? '' : ' class="on"'}`)).join(''))}</div>
    </div>
  </div>
</section>

<section class="h3-sec" id="gap">
  <div class="wrap gap">
    <div>
      <h2 class="h3-t">${c.gap_h}</h2>
      <p class="h3-p">${c.gap_p}</p>
      <dl class="care-l">${c.gap.map(([t, p]) => `<div><dt>${t}</dt><dd>${p}</dd></div>`).join('')}</dl>
    </div>
    <div class="draft"><div class="win-bar"><i></i><b>${c.sample[0]}</b></div><div class="draft-b">
      <p class="dq">${c.sample[1]}</p>
      <p>${c.sample[2]}</p>
      <table><tr><th scope="row">${c.sample[3]}</th><td class="blank">${c.sample[4]}</td></tr><tr><th scope="row">${c.sample[5]}</th><td>${c.sample[6]}</td></tr></table>
    </div></div>
  </div>
</section>

<section class="h3-sec h3-white" id="corpus">
  <div class="wrap corp">
    <div class="corp-ph">${img('facts', 1200, 800, '')}${img('newsroom', 1200, 800, '')}</div>
    <div>
      <h2 class="h3-t">${c.corpus_h}</h2>
      <p class="h3-p">${c.corpus_p}</p>
      <dl>${c.corpus.map(([t, p]) => `<dt>${t}</dt><dd>${p}</dd>`).join('')}</dl>
      <p class="no">${c.corpus_no}</p>
    </div>
  </div>
</section>

<section class="h3-sec" id="media">
  <div class="wrap">
    <div class="med">
      <div>
        <h2 class="h3-t">${c.media_h}</h2>
        <p class="h3-p">${c.media_p}</p>
        <p class="med-read">${c.media_read}</p>
        <dl class="tests">${c.tests.map(([t, p]) => `<div><dt>${t}</dt><dd>${p}</dd></div>`).join('')}</dl>
      </div>
      <figure class="board">
        <figcaption>${c.media_t}</figcaption>
        <ol>${MEDIA.map(([n, v]) => `<li><span>${n}</span><b>${pct(v.toFixed(1))}</b><i style="width:${(v / 28 * 100).toFixed(1)}%"></i></li>`).join('')}</ol>
        <p class="h3-note">${c.media_src}</p>
        <a class="h3-link" href="${d.hero2.src_href}">${c.media_link}</a>
      </figure>
    </div>
    <p class="med-own">${c.media_own}</p>
  </div>
</section>

<section class="h3-sec h3-engs" id="engines">
  <div class="wrap">
    <h2 class="h3-t">${c.eng_h}</h2>
    <div class="eng-t">
${c.eng.map(([t, p], i) => `      <div class="eng-r"><div class="eng-chips">${GROUPS[i].map(chip).join('')}</div><h3>${t}</h3><p>${p}</p></div>`).join('\n')}
    </div>
    <p class="h3-note">${c.eng_note}</p>
  </div>
</section>

<section class="h3-sec" id="why">
  <div class="wrap">
    <h2 class="h3-t">${c.why_h}</h2>
    <div class="why-g">
${c.why.map(([t, p]) => `      <div><h3>${t}</h3><p>${p}</p></div>`).join('\n')}
    </div>
  </div>
</section>

<section class="h3-sec h3-white" id="care">
  <div class="wrap care">
    <div class="care-ph">${img('care', 1200, 800, '')}</div>
    <div>
      <h2 class="h3-t">${c.care_h}</h2>
      <p class="h3-p">${c.care_p}</p>
      <dl class="care-l">${c.care.map(([t, p]) => `<div><dt>${t}</dt><dd>${p}</dd></div>`).join('')}</dl>
    </div>
  </div>
</section>

<section id="who">
  <div class="who-ph">${img('partners', 2000, 1125)}</div>
  <div class="wrap"><div class="who-card">
    <h2 class="h3-t">${c.who_h}</h2>
    <div class="who-g">
${c.who.map(([t, p, a], i) => `      <div>${img(WHO[i][0], 1200, 800, '')}<h3>${t}</h3><p>${p}</p><a class="h3-link" href="${to(WHO[i][1])}">${a}</a></div>`).join('\n')}
    </div>
  </div></div>
</section>

<section class="h3-sec" id="methods">
  <div class="wrap lp">
    <div>
      <h2 class="h3-t">${c.line_h}</h2>
      <ul class="lines">${c.lines.map((l) => `<li>${l}</li>`).join('')}</ul>
      <a class="h3-link" href="https://app.memecmo.ai/standard/MemeCMO_AI_Visibility_Measurement_Standard_v1.1.pdf">${c.line_link}</a>
    </div>
    <div id="pricing">
      <h2 class="h3-t">${c.price_h}</h2>
${c.prices.map(([n, u, p]) => `      <div class="price"><b>${n}</b><span>${u}</span><p>${p}</p></div>`).join('\n')}
      <p class="price-n">${c.price_p}<br>${c.price_partner}</p>
      <a class="h3-link" href="${href('pricing')}">${c.price_link}</a>
    </div>
  </div>
</section>

<section class="h3-sec h3-faq" id="faq">
  <div class="wrap fq">
    <div>
      <h2 class="h3-t">${c.faq_h}</h2>
      <p class="mk" id="market"><b>${c.market_h}</b>${c.markets} <a class="h3-link" href="https://us.memecmo.ai/">${c.market_link}</a></p>
    </div>
    <div class="faq-list">
      ${faqIds.map(faq).join('\n      ')}
      <details class="faq-item more"><summary>${c.faq_more}</summary><div class="faq-list">
      ${rest.map(faq).join('\n      ')}
      </div></details>
    </div>
  </div>
</section>

<section class="h3-contact" id="contact">
  ${img('dusk', 2000, 1125)}
  <div class="wrap">
    <div>
      <h2 class="h3-t">${c.contact_h}</h2>
      <p class="h3-p">${c.contact_p}</p>
      <div class="mail"><div class="c-label">${d.contact.email_label}</div><div class="c-value"><a href="mailto:samchan@memecmo.ai">samchan@memecmo.ai</a></div>
      <div class="c-label">${d.contact.hq_label}</div><div class="c-value">${d.contact.hq_value}</div></div>
    </div>
    {{FORM_CARD}}
  </div>
</section>

`;
};
module.exports.UPDATED = UPDATED;
module.exports.SCRIPT = `
// The product window shows the screen of the step in view.
const steps=[...document.querySelectorAll('.how-step')],panes=[...document.querySelectorAll('.how-pane img')];
if(steps.length){const so=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting)panes.forEach(p=>p.classList.toggle('on',p.dataset.shot===x.target.dataset.shot))}),{rootMargin:'-42% 0px -42% 0px'});steps.forEach(s=>so.observe(s))}
`;
