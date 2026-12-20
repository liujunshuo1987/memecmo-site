# -*- coding: utf-8 -*-
"""The site navigation for the Python page builders (articles, GEO in Vietnam,
media partner). One definition for every page: _src/nav.json, which build.js
and build-about.js read too. The items and the rule for changing them are in that file."""
import html
import json
import os

_NAV = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nav.json'), encoding='utf-8'))
ITEMS = _NAV['items']


def home(locale):
    return '/' if locale == 'en' else '/%s/' % locale


def links(locale):
    """[(key, label, href)] for a site locale (en, zh, zh-hant, vi, id, th, fil, ms)."""
    labels = _NAV['labels'].get(locale) or _NAV['labels']['en']
    app = _NAV['app_lang'].get(locale, 'en')
    return [(k, labels[k], _NAV['href'][k].replace('{home}', home(locale)).replace('{app}', app)) for k in ITEMS]


def anchors(locale, here=None, cls_on='on'):
    """The nav's <a> elements, for a page's <nav>. `here` marks the current item."""
    out = []
    for key, label, href in links(locale):
        on = ' class="%s"' % cls_on if key == here else ''
        out.append('<a%s href="%s">%s</a>' % (on, html.escape(href, quote=True), html.escape(label)))
    return ''.join(out)


def patch_static(path, locale='en', here=None):
    """Rewrite the links inside the first <nav>…</nav> of a hand-kept page (compare/)."""
    s = open(path, encoding='utf-8').read()
    a, b = s.find('<nav>'), s.find('</nav>')
    if a < 0 or b < a:
        raise SystemExit('no <nav> in %s' % path)
    new = s[:a] + '<nav>\n      ' + anchors(locale, here).replace('</a><a', '</a>\n      <a') + '\n    ' + s[b:]
    if new != s:
        open(path, 'w', encoding='utf-8').write(new)
    return new != s
