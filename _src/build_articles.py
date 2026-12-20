#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the Articles column: one index page per site locale and the article pages.

  python3 _src/build_articles.py      (then node _src/build.js, which reads the registry for the sitemap)

  /articles/  /zh/articles/  /zh-hant/articles/  /vi/articles/  /id/articles/  /th/articles/  /fil/articles/  /ms/articles/
  /<locale>/articles/<slug>/          an article in that language
  _src/articles/registry.json        every article and index URL, for build.js (sitemap)

An index lists every article, in the locale's language when a version exists, else the nearest one
(zh-hant -> zh, then English). To add an article: write its page builder like render_snapshot below
and add it to entries().
"""
import html
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src')
sys.path.insert(0, os.path.join(SRC, 'articles'))
sys.path.insert(0, SRC)
import sea_ai_sources_2026_11 as SNAP  # noqa: E402
import build_geo_vietnam as GEO  # noqa: E402

SITE = 'https://memecmo.ai'
e = html.escape
LOCALES = ['en', 'zh', 'zh-hant', 'vi', 'id', 'th', 'fil', 'ms']
HREFLANG = {'en': 'en', 'zh': 'zh-Hans', 'zh-hant': 'zh-Hant', 'vi': 'vi', 'id': 'id', 'th': 'th', 'fil': 'fil', 'ms': 'ms'}
NATIVE = {'en': 'English', 'zh': '中文', 'zh-hant': '繁體中文', 'vi': 'Tiếng Việt', 'id': 'Bahasa Indonesia', 'th': 'ภาษาไทย', 'fil': 'Filipino', 'ms': 'Bahasa Melayu'}
FALLBACK = {'en': ['en'], 'zh': ['zh', 'en'], 'zh-hant': ['zh', 'en'], 'vi': ['vi', 'en'], 'id': ['id', 'en'], 'th': ['th', 'en'], 'fil': ['en'], 'ms': ['en']}
NAV = {
    'en': ('Articles', 'About', 'Compare', 'Demo'),
    'zh': ('文章', '关于我们', '平台对比', '演示'),
    'zh-hant': ('文章', '關於我們', '平台對比', '演示'),
    'vi': ('Bài viết', 'Về chúng tôi', 'So sánh', 'Demo'),
    'id': ('Artikel', 'Tentang', 'Perbandingan', 'Demo'),
    'th': ('บทความ', 'เกี่ยวกับเรา', 'เปรียบเทียบ', 'เดโม'),
    'fil': ('Mga Artikulo', 'Tungkol', 'Paghahambing', 'Demo'),
    'ms': ('Artikel', 'Tentang kami', 'Perbandingan', 'Demo'),
}
INDEX = {
    'en': ('Articles', 'Research and guides from MemeCMO on how AI engines answer buyers in Southeast Asia. Published from time to time.', 'Also in'),
    'zh': ('文章', 'MemeCMO 关于东南亚 AI 如何回答买家问题的研究与指南，不定期更新。', '其他语言'),
    'zh-hant': ('文章', 'MemeCMO 關於東南亞 AI 如何回答買家問題的研究與指南，不定期更新。文章以簡體中文或英文刊出。', '其他語言'),
    'vi': ('Bài viết', 'Nghiên cứu và hướng dẫn của MemeCMO về cách các công cụ AI trả lời người mua ở Đông Nam Á, cập nhật không định kỳ.', 'Ngôn ngữ khác'),
    'id': ('Artikel', 'Riset dan panduan MemeCMO tentang cara mesin AI menjawab pembeli di Asia Tenggara, diperbarui sewaktu-waktu.', 'Bahasa lain'),
    'th': ('บทความ', 'งานวิจัยและคู่มือจาก MemeCMO ว่าด้วยวิธีที่ AI ตอบคำถามของผู้ซื้อในเอเชียตะวันออกเฉียงใต้ อัปเดตเป็นระยะ', 'ภาษาอื่น'),
    'fil': ('Mga Artikulo', 'Pananaliksik at gabay ng MemeCMO kung paano sumasagot ang mga AI engine sa mga mamimili sa Timog-Silangang Asya. Ina-update paminsan-minsan. Nasa Ingles ang mga artikulo.', 'Iba pang wika'),
    'ms': ('Artikel', 'Kajian dan panduan MemeCMO tentang cara enjin AI menjawab pembeli di Asia Tenggara, dikemas kini dari semasa ke semasa. Artikel diterbitkan dalam bahasa Inggeris.', 'Bahasa lain'),
}
FOOT = {'en': 'MemeCMO Tech Limited · Hong Kong CR No. 80218619', 'zh': 'MemeCMO Tech Limited · 香港公司注册编号 80218619',
        'zh-hant': 'MemeCMO Tech Limited · 香港公司註冊編號 80218619', 'vi': 'MemeCMO Tech Limited · Số ĐKKD Hồng Kông 80218619',
        'id': 'MemeCMO Tech Limited · No. Pendaftaran Perusahaan Hong Kong 80218619', 'th': 'MemeCMO Tech Limited · ทะเบียนบริษัทฮ่องกง 80218619',
        'fil': 'MemeCMO Tech Limited · Hong Kong CR No. 80218619', 'ms': 'MemeCMO Tech Limited · No. Pendaftaran Syarikat Hong Kong 80218619'}
MONTHS_ID = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
MONTHS_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def prefix(lc):
    return '' if lc == 'en' else lc + '/'


def index_url(lc):
    return '/' + prefix(lc) + 'articles/'


def home_url(lc):
    return '/' + prefix(lc)


def fmt_date(iso, lc):
    y, m, d = (int(x) for x in iso.split('-'))
    if lc in ('zh', 'zh-hant'):
        return '%d 年 %d 月 %d 日' % (y, m, d)
    if lc in ('vi', 'th'):
        return '%02d/%02d/%d' % (d, m, y)
    if lc in ('id', 'ms'):
        return '%d %s %d' % (d, MONTHS_ID[m - 1], y)
    return '%d %s %d' % (d, MONTHS_EN[m - 1], y)


# ---------------------------------------------------------------- shared look
CSS = GEO.CSS + """
html[lang=th] body{font-family:-apple-system,"Segoe UI","Noto Sans Thai","Thonburi","Leelawadee UI",Roboto,Arial,sans-serif}
header.site nav a.on{color:var(--ink);font-weight:600}
.langs{font-size:12.5px;color:var(--faint);margin:-6px 0 22px}.langs a{color:var(--dim);margin-right:12px}.langs b{color:var(--ink);font-weight:600;margin-right:12px}
.meta{font-size:13px;color:var(--faint);margin:-18px 0 26px}.mt{font-size:13px;color:var(--faint);margin:-4px 0 18px}
.toc{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13.5px;margin:0 0 8px}nav.toc a{color:var(--press);text-decoration:none;margin-left:0}
table.sites td{padding-top:6px;padding-bottom:6px}table.sites tr.grp td{border-top:2px solid rgba(58,30,34,.14)}table.sites td{white-space:nowrap}table.sites td:first-child{font-weight:600}table.sites td small{display:inline;margin-left:6px}
.wrap p a,.also a,.langs a{color:var(--press)}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:14px}
.fact{background:var(--surface);border:1px solid var(--edge);border-radius:14px;padding:16px 16px 14px}
.fact b{display:block;font-size:26px;line-height:1.15;color:var(--press);margin-bottom:6px}.fact p{margin:0;font-size:14px;color:var(--dim)}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:22px;margin-top:10px}
.cols h3{font-size:16px;margin:8px 0 6px}
.bar-row{display:grid;grid-template-columns:minmax(0,1fr) 3.2em;gap:4px 10px;align-items:center;font-size:13.5px;margin:8px 0}
.bar-row span{grid-column:1/-1;color:var(--dim)}.bar-row i{display:block;height:10px;border-radius:4px;background:#D3C2BA}
.bar-row i.hi{background:var(--brand)}.bar-row b{font-variant-numeric:tabular-nums;text-align:right}
.scroll{overflow-x:auto}
td small,th small{display:block;font-weight:400;color:var(--faint);font-size:12px}
td.lead-cell{background:rgba(199,107,122,.10)}
caption{caption-side:top;text-align:left;font-size:13.5px;font-weight:600;padding:4px 0 2px}
dl.method{display:grid;grid-template-columns:9em minmax(0,1fr);gap:8px 18px;font-size:14.5px}dl.method dt{font-weight:600}dl.method dd{margin:0;color:var(--dim)}
.cite{font-size:13.5px;color:var(--dim);background:var(--raised);border-radius:10px;padding:12px 14px}
.cta-box{background:var(--surface);border:1px solid var(--edge);border-radius:14px;padding:22px 24px;margin-top:44px}
.cta-box h2{margin-top:0}.mail{font-size:13px;color:var(--faint);margin-left:10px}
ul.idx{list-style:none;padding:0;margin:0}ul.idx li{background:var(--surface);border:1px solid var(--edge);border-radius:14px;padding:18px 22px;margin-bottom:14px}
ul.idx h2{font-size:19px;margin:2px 0 8px}ul.idx h2 a{color:var(--ink);text-decoration:none}ul.idx h2 a:hover{color:var(--press)}
ul.idx p{margin:0 0 8px;font-size:14.5px;color:var(--dim)}.when{font-size:12.5px;color:var(--faint)}.also{font-size:12.5px;color:var(--faint)}.also a{color:var(--dim);margin-left:8px}
@media(max-width:640px){dl.method{grid-template-columns:1fr}dl.method dd{margin-bottom:6px}header.site{flex-wrap:wrap;gap:8px}nav a{margin-left:0;margin-right:14px}}
"""


def header(lc, here_index=False):
    a, ab, cmp, demo = NAV[lc]
    about = '/' + prefix(lc) + 'about/'
    return ('<header class="site"><a class="logo" href="%s">%s MemeCMO</a><nav><a%s href="%s">%s</a><a href="%s">%s</a>'
            '<a href="/compare/">%s</a><a href="https://app.memecmo.ai/demo">%s</a></nav></header>') % (
        home_url(lc), GEO.LOGO, ' class="on"' if here_index else '', index_url(lc), e(a), about, e(ab), e(cmp), e(demo))


def doc(lc, title, desc, url, alternates, ld, body, og_type='article'):
    alt = '\n'.join('<link rel="alternate" hreflang="%s" href="%s">' % (h, u) for h, u in alternates)
    lds = '\n'.join('<script type="application/ld+json">\n%s\n</script>' % json.dumps(x, ensure_ascii=False, indent=1) for x in ld)
    return '''<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%(title)s | MemeCMO</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url)s">
%(alt)s
<link rel="icon" type="image/svg+xml" href="/favicon.svg?v=2">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png?v=2">
<link rel="shortcut icon" href="/favicon.ico?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2">
<meta property="og:type" content="%(og)s">
<meta property="og:url" content="%(url)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="https://memecmo.ai/og.png">
%(ld)s
<style>%(css)s</style>
</head>
<body>
<div class="wrap">
%(body)s
<footer>%(foot)s · <a href="/llms.txt">llms.txt</a></footer>
</div>
</body>
</html>
''' % {'lang': HREFLANG[lc] if lc != 'zh' else 'zh-Hans', 'title': e(title), 'desc': e(desc), 'url': url, 'alt': alt, 'og': og_type,
       'ld': lds, 'css': CSS, 'body': body, 'foot': e(FOOT[lc])}


# ---------------------------------------------------------------- the snapshot article
DATA = json.load(open(os.path.join(SRC, 'articles', 'data', SNAP.SLUG + '.json'), encoding='utf-8'))
CSV_SRC = os.path.join(SRC, 'articles', 'data', SNAP.SLUG + '.csv')
CSV_URL = '/articles/%s/%s.csv' % (SNAP.SLUG, SNAP.SLUG)
CC = ['VN', 'TH', 'ID']
CATS = ['appliances', 'cosmetics', 'e2w']
SHOWN = ['retail', 'news', 'social', 'brand', 'health']


def pct(a, b):
    return '%d%%' % int(100.0 * a / b + 0.5)


def num(n, lc):
    s = '{:,}'.format(n)
    return s.replace(',', '.') if lc in ('vi', 'id') else s


def frac(a, b, lc):
    return '%s/%s' % (num(a, lc), num(b, lc))


def snap_url(lc):
    return '/' + prefix(lc) + 'articles/' + SNAP.SLUG + '/'


def country_lead(cc):
    ci = DATA['mix_country'][cc]['ci95']
    top = sorted(ci, key=lambda g: -DATA['mix_country'][cc]['counts'][g])
    a, b = top[0], top[1]
    return a if ci[a][0] > ci[b][1] else None


def fill(lc):
    D = DATA
    st, cat = D['named_by_stage'], D['named_consideration_by_category']
    mc = D['mix_country']
    bs = D['brand_site_reach']
    bsv = sorted(int(100.0 * a / b + 0.5) for a, b in bs.values())
    avg = ('%.1f' % D['brands_per_named_answer'])
    rep = D['repeat_ask_changed']
    ns = D['no_shared_source']['Perplexity-Sonar|google_aio']
    return {
        'questions': num(D['questions'], lc), 'answers': num(D['answers'], lc), 'src_answers': num(D['source_answers'], lc),
        'published': fmt_date(SNAP.PUBLISHED, lc),
        'buy': pct(*st['consideration']), 'learn': pct(*st['discovery']), 'cmp': pct(*st['comparison']),
        'avg': avg.replace('.', ',') if lc in ('vi', 'id') else avg,
        'app': pct(*cat['appliances']), 'cos': pct(*cat['cosmetics']), 'e2w': pct(*cat['e2w']),
        'vn_retail': pct(mc['VN']['counts']['retail'], mc['VN']['citations']),
        'id_news': pct(mc['ID']['counts']['news'], mc['ID']['citations']),
        'th_social': pct(mc['TH']['counts']['social'], mc['TH']['citations']),
        'th_brand': pct(mc['TH']['counts']['brand'], mc['TH']['citations']),
        'noshare': pct(*ns), 'bs_range': '%d–%d%%' % (bsv[0], bsv[-1]),
        'bs_vn': pct(*bs['VN']), 'bs_th': pct(*bs['TH']), 'bs_id': pct(*bs['ID']),
        'rep': pct(*rep), 'rep_n': frac(rep[0], rep[1], lc),
    }


def render_snapshot(lc):
    c = SNAP.COPY[lc]
    F = fill(lc)
    t = lambda s: s.format(**F)  # noqa: E731
    url = SITE + snap_url(lc)
    alts = [(HREFLANG[x], SITE + snap_url(x)) for x in SNAP.LANGS] + [('x-default', SITE + snap_url('en'))]
    langs = ' '.join('<b>%s</b>' % NATIVE[x] if x == lc else '<a href="%s" hreflang="%s">%s</a>' % (snap_url(x), HREFLANG[x], NATIVE[x]) for x in SNAP.LANGS)
    ids = ['facts', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 's8', 's10']
    toc = ''.join('<a href="#%s">%s</a>' % (i, e(n)) for i, n in zip(ids, c['toc']))
    facts = ''.join('<div class="fact"><b>%s</b><p>%s</p></div>' % (e(t(n)), e(t(p))) for n, p in c['facts'])

    s1 = ''.join('<tr><td>%s</td><td>%s</td><td class="num"><b>%s</b> <small>%s</small></td></tr>' % (
        e(c['stages'][s]), e(c['examples'][s]), pct(*DATA['named_by_stage'][s]), frac(*DATA['named_by_stage'][s], lc))
        for s in ('consideration', 'discovery', 'comparison'))

    cols = []
    for cc in CC:
        m = DATA['mix_country'][cc]
        lead = country_lead(cc)
        rows = sorted(SHOWN, key=lambda g: -m['counts'][g])
        top = max(m['counts'][g] for g in SHOWN)
        bars = ''.join('<div class="bar-row"><span>%s</span><i class="%s" style="width:%.1f%%"></i><b>%s</b></div>' % (
            e(c['groups'][g]), 'hi' if g == lead else '', 100.0 * m['counts'][g] / top, pct(m['counts'][g], m['citations'])) for g in rows)
        cols.append('<div><h3>%s</h3>%s</div>' % (e(c['countries'][cc]), bars))

    mrows = []
    for cc in CC:
        cells = []
        for cat in CATS:
            v = DATA['mix_cell'][cc + '-' + cat]
            n, S = v['counts'], v['citations']
            first = v['first']
            second_n = n[v['second']]
            seconds = [g for g in ['retail', 'news', 'social', 'brand', 'review', 'health'] if g != first and n[g] == second_n]
            sec = ' / '.join(c['short'][g] for g in seconds) + ' ' + pct(second_n, S)
            sub = ('%s; %s %s' % (c['clear'], c['next'], sec)) if v['clear_lead'] else ('%s: %s' % (c['close'], sec))
            cells.append('<td%s><b>%s %s</b><small>%s</small></td>' % (' class="lead-cell"' if v['clear_lead'] else '', e(c['short'][first]), pct(n[first], S), e(sub)))
        mrows.append('<tr><th scope="row">%s</th>%s</tr>' % (e(c['countries'][cc]), ''.join(cells)))
    matrix = '<div class="scroll"><table><tr><th></th>%s</tr>%s</table></div>' % (''.join('<th>%s</th>' % e(c['cats'][x]) for x in CATS), ''.join(mrows))

    s4 = []
    for cc in CC:
        trs = []
        for cat in CATS:
            v = DATA['top_sites'][cc + '-' + cat]
            for i, s in enumerate(v['sites']):
                trs.append('<tr%s><td>%s</td><td>%s</td><td>%s</td><td class="num"><b>%s</b> <small>%s</small></td></tr>' % (
                    ' class="grp"' if i == 0 else '', e(c['cats'][cat]) if i == 0 else '', e(s['domain']),
                    e(c['site_notes'].get(s['domain'], c['kinds'][s['kind']])), pct(s['answers'], v['answers']), frac(s['answers'], v['answers'], lc)))
        s4.append('<h3>%s</h3><div class="scroll"><table class="sites"><tr><th></th><th>%s</th><th>%s</th><th>%s</th></tr>%s</table></div>' % (
            e(c['countries'][cc]), e(c['s4_head'][0]), e(c['s4_head'][1]), e(c['s4_head'][2]), ''.join(trs)))
    eng = c['engines']
    t1 = ''.join('<tr><td>%s</td><td class="num">%s</td><td class="num"><b>%s</b></td></tr>' % (
        e('%s %s %s' % (eng[k.split('|')[0]], c['and'], eng[k.split('|')[1]])), num(b, lc), pct(a, b)) for k, (a, b) in DATA['no_shared_source'].items())
    t2 = ''.join('<tr><td>%s</td>%s</tr>' % (e(eng[x]), ''.join('<td class="num">%s</td>' % pct(*DATA['local_domain_share'][x + '|' + cc]) for cc in CC))
                 for x in ('Perplexity-Sonar', 'google_aio', 'Claude-Sonnet-4.5'))
    conc = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (e(c['countries'][cc]), ''.join(
        '<td class="num">%s</td>' % pct(*DATA['top3_concentration'][cc + '-' + cat]) for cat in CATS)) for cc in CC)
    s7 = ''.join('<li><b>%s</b> — %s</li>' % (e(h), e(t(p))) for h, p in c['s7'])
    s8 = ''.join('<dt>%s</dt><dd>%s</dd>' % (e(h), e(t(p))) for h, p in c['s8'])
    s9 = ''.join('<li>%s</li>' % e(x) for x in c['s9'])
    mail = 'mailto:samchan@memecmo.ai?subject=' + 'Brand%20measurement%20%C2%B7%20Southeast%20Asia'

    body = '''%(header)s
<div class="kicker">%(kicker)s</div>
<h1>%(h1)s</h1>
<p class="meta">%(dates)s</p>
<p class="langs">%(langs)s</p>
%(mt)s<p class="lead">%(lead)s</p>
<nav class="toc" aria-label="Contents">%(toc)s</nav>
<h2 id="facts">%(facts_h)s</h2><div class="facts">%(facts)s</div>
<h2 id="s1">%(s1_h)s</h2><p>%(s1_p)s</p>
<div class="scroll"><table><tr><th>%(h1a)s</th><th>%(h1b)s</th><th>%(h1c)s</th></tr>%(s1)s</table></div>
<p class="note">%(s1_note)s</p>
<h2 id="s2">%(s2_h)s</h2><p>%(s2_p)s</p><div class="cols">%(cols)s</div><p class="note">%(s2_note)s</p>
<h2 id="s3">%(s3_h)s</h2><p>%(s3_p)s</p>%(matrix)s
<h2 id="s4">%(s4_h)s</h2><p>%(s4_p)s</p>%(s4)s
<h2 id="s5">%(s5_h)s</h2><p>%(s5_p)s</p>
<div class="scroll"><table><tr><th>%(h5a)s</th><th>%(h5b)s</th><th>%(h5c)s</th></tr>%(t1)s</table></div>
<div class="scroll"><table><caption>%(cap2)s</caption><tr><th>%(h6a)s</th><th>%(h6b)s</th><th>%(h6c)s</th><th>%(h6d)s</th></tr>%(t2)s</table></div>
<p class="note">%(s5_note)s</p>
<h2 id="s6">%(s6_h)s</h2><p>%(s6_p)s</p>
<div class="scroll"><table><caption>%(s6_cap)s</caption><tr><th></th>%(cathead)s</tr>%(conc)s</table></div>
<p>%(s6_p2)s</p>
<h2 id="s7">%(s7_h)s</h2><ul class="plain">%(s7)s</ul><p class="note">%(s7_note)s</p>
<h2 id="s8">%(s8_h)s</h2><dl class="method">%(s8)s</dl>
<h2 id="s9">%(s9_h)s</h2><ul class="plain">%(s9)s</ul>
<h2 id="s10">%(s10_h)s</h2><p>%(s10_p)s <a href="%(csv)s">%(s10_link)s</a></p><p class="cite">%(cite)s</p>
<div class="cta-box"><h2>%(cta_h)s</h2><p>%(cta_p)s</p><a class="cta" href="%(mail)s">%(cta)s</a><span class="mail">%(cta_mail)s</span></div>''' % {
        'header': header(lc), 'kicker': e(c['kicker']), 'h1': e(c['h1']), 'dates': e(t(c['dates'])), 'langs': langs,
        'mt': ('<p class="mt">%s</p>' % e(c['mt_note'])) if c['mt_note'] else '', 'lead': e(t(c['lead'])), 'toc': toc,
        'facts_h': e(c['facts_h']), 'facts': facts, 's1_h': e(c['s1_h']), 's1_p': e(c['s1_p']),
        'h1a': e(c['s1_head'][0]), 'h1b': e(c['s1_head'][1]), 'h1c': e(c['s1_head'][2]), 's1': s1, 's1_note': e(t(c['s1_note'])),
        's2_h': e(c['s2_h']), 's2_p': e(t(c['s2_p'])), 'cols': ''.join(cols), 's2_note': e(c['s2_note']),
        's3_h': e(c['s3_h']), 's3_p': e(c['s3_p']), 'matrix': matrix, 's4_h': e(c['s4_h']), 's4_p': e(c['s4_p']), 's4': ''.join(s4),
        's5_h': e(c['s5_h']), 's5_p': e(c['s5_p']), 'h5a': e(c['s5_head1'][0]), 'h5b': e(c['s5_head1'][1]), 'h5c': e(c['s5_head1'][2]), 't1': t1,
        'cap2': e(c['s5_cap2']), 'h6a': e(c['s5_head2'][0]), 'h6b': e(c['s5_head2'][1]), 'h6c': e(c['s5_head2'][2]), 'h6d': e(c['s5_head2'][3]), 't2': t2,
        's5_note': e(c['s5_note']), 's6_h': e(c['s6_h']), 's6_p': e(t(c['s6_p'])), 's6_cap': e(c['s6_cap']),
        'cathead': ''.join('<th>%s</th>' % e(c['cats'][x]) for x in CATS), 'conc': conc, 's6_p2': e(c['s6_p2']),
        's7_h': e(c['s7_h']), 's7': s7, 's7_note': e(c['s7_note']), 's8_h': e(c['s8_h']), 's8': s8, 's9_h': e(c['s9_h']), 's9': s9,
        's10_h': e(c['s10_h']), 's10_p': e(c['s10_p']), 'csv': CSV_URL, 's10_link': e(c['s10_link']), 'cite': e(c['cite']),
        'cta_h': e(c['cta_h']), 'cta_p': e(c['cta_p']), 'mail': mail, 'cta': e(c['cta']), 'cta_mail': e(c['cta_mail']),
    }
    dataset_id = SITE + snap_url('en') + '#dataset'
    ld = [
        {'@context': 'https://schema.org', '@type': 'Article', '@id': url + '#article', 'headline': c['h1'], 'name': c['title'],
         'description': c['desc'], 'inLanguage': HREFLANG[lc], 'url': url, 'mainEntityOfPage': url,
         'datePublished': SNAP.PUBLISHED, 'dateModified': SNAP.PUBLISHED, 'image': SITE + '/og.png',
         'author': {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'MemeCMO'}, 'publisher': {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'MemeCMO'},
         'about': ['Generative Engine Optimization', 'AI search sources', 'Southeast Asia'], 'isBasedOn': {'@id': dataset_id}},
        {'@context': 'https://schema.org', '@type': 'Dataset', '@id': dataset_id, 'name': SNAP.COPY['en']['title'],
         'description': SNAP.COPY['en']['desc'], 'url': SITE + snap_url('en'), 'temporalCoverage': '2026-11-28/2026-11-29',
         'spatialCoverage': [{'@type': 'Country', 'name': n} for n in ('Vietnam', 'Thailand', 'Indonesia')],
         'variableMeasured': ['share of AI answers naming a brand, by question type', 'share of citations by type of website',
                              'share of answers citing each website', 'questions with no source shared between two engines',
                              'share of citations on websites of the country', 'share of brand mentions taken by the top three brands'],
         'creator': {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'MemeCMO'},
         'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': SITE + CSV_URL}]},
    ]
    return doc(lc, c['title'], c['desc'], url, alts, ld, body)


# ---------------------------------------------------------------- registry and index pages
def entries():
    zh = GEO.zh_punct
    return [
        {'id': SNAP.SLUG, 'date': SNAP.PUBLISHED,
         'versions': {lc: {'url': snap_url(lc), 'title': SNAP.COPY[lc]['h1'], 'summary': SNAP.COPY[lc]['summary']} for lc in SNAP.LANGS}},
        {'id': 'geo-vietnam', 'date': GEO.UPDATED,
         'versions': {k: {'url': '/' + GEO.PATHS[k] + '/', 'title': zh(GEO.C[k]['h1']) if k == 'zh' else GEO.C[k]['h1'],
                          'summary': zh(GEO.C[k]['desc']) if k == 'zh' else GEO.C[k]['desc']} for k in ('en', 'vi', 'zh')}},
    ]


def render_index(lc, items):
    title, intro, also = INDEX[lc]
    url = SITE + index_url(lc)
    lis = []
    for it in sorted(items, key=lambda x: x['date'], reverse=True):
        v = next(it['versions'][x] for x in FALLBACK[lc] if x in it['versions'])
        chosen = next(x for x in FALLBACK[lc] if x in it['versions'])
        others = ''.join('<a href="%s" hreflang="%s">%s</a>' % (w['url'], HREFLANG[x], NATIVE[x]) for x, w in it['versions'].items() if x != chosen)
        lis.append('<li><div class="when">%s</div><h2><a href="%s" hreflang="%s">%s</a></h2><p>%s</p>%s</li>' % (
            e(fmt_date(it['date'], lc)), v['url'], HREFLANG[chosen], e(v['title']), e(v['summary']),
            ('<div class="also">%s:%s</div>' % (e(also), others)) if others else ''))
    langs = ' '.join('<b>%s</b>' % NATIVE[x] if x == lc else '<a href="%s" hreflang="%s">%s</a>' % (index_url(x), HREFLANG[x], NATIVE[x]) for x in LOCALES)
    body = '%s\n<h1>%s</h1>\n<p class="langs">%s</p>\n<p class="lead">%s</p>\n<ul class="idx">%s</ul>' % (
        header(lc, True), e(title), langs, e(intro), ''.join(lis))
    alts = [(HREFLANG[x], SITE + index_url(x)) for x in LOCALES] + [('x-default', SITE + index_url('en'))]
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', '@id': url + '#page', 'name': title, 'description': intro, 'url': url,
           'inLanguage': HREFLANG[lc], 'isPartOf': {'@id': SITE + '/#website'},
           'mainEntity': {'@type': 'ItemList', 'itemListElement': [
               {'@type': 'ListItem', 'position': i + 1, 'url': SITE + next(it['versions'][x] for x in FALLBACK[lc] if x in it['versions'])['url']}
               for i, it in enumerate(sorted(items, key=lambda x: x['date'], reverse=True))]}}]
    return doc(lc, title, intro, url, alts, ld, body, og_type='website')


def write(rel, text):
    path = os.path.join(ROOT, rel, 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('wrote', rel + '/index.html')


if __name__ == '__main__':
    items = entries()
    for lc in SNAP.LANGS:
        write(prefix(lc) + 'articles/' + SNAP.SLUG, render_snapshot(lc))
    shutil.copyfile(CSV_SRC, os.path.join(ROOT, CSV_URL.lstrip('/')))
    print('wrote', CSV_URL.lstrip('/'))
    for lc in LOCALES:
        write(prefix(lc) + 'articles', render_index(lc, items))
    reg = {'indexes': {lc: index_url(lc) for lc in LOCALES}, 'hreflang': HREFLANG,
           'articles': [{'id': it['id'], 'date': it['date'], 'urls': {lc: v['url'] for lc, v in it['versions'].items()}} for it in items]}
    with open(os.path.join(SRC, 'articles', 'registry.json'), 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1)
    print('wrote _src/articles/registry.json')
