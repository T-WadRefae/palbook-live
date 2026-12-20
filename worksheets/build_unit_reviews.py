# -*- coding: utf-8 -*-
# Generator for the per-unit REVIEW sheets (مراجعة الوحدة) — one PDF per unit,
# shown in the app under each unit, after its last lesson.
#
# Same "T. Wad Refae" notebook design system as every other worksheet: the CSS is
# read from build_passive_voice.py so all sheets stay identical.
#
# Fixed structure of every review (the teacher's order, 2026-12):
#   1. Vocabulary table — every word of the unit, its Arabic meaning, a synonym / antonym
#   2. Fill in the blanks (word bank)
#   3. Reading passage → True/False → comprehension questions → find a synonym / antonym in it
#   4. Grammar — the rule explained, then book-style questions + "Correct the verbs"
#   5. Answer key on a separate last page
#
# Unit content lives in unit_reviews/g<grade>_u<unit>.py (a dict called UNIT).
# Usage:  python3 build_unit_reviews.py [g9_u1 g9_u2 ...]   (no args = all units)
# then:   node export_unit_reviews.mjs                       (HTML → A4 PDF + overflow check)
import os, re, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'public', 'worksheets', 'unit-reviews')
SRC = os.path.join(HERE, 'unit_reviews')

_pv = open(os.path.join(HERE, 'build_passive_voice.py'), encoding='utf-8').read()
_i = _pv.index("CSS = r'''") + len("CSS = r'''")
BASE_CSS = _pv[_i:_pv.index("'''", _i)]
LINK = re.search(r'LINK = \'(.*?)\'\n', _pv).group(1)

EXTRA_CSS = r'''
  /* ---- unit-review additions (same tokens) ---- */
  table{direction:ltr}
  table.vocab{font-size:13.5px;margin:4px 0}
  table.vocab th{font-size:13px;padding:3px 5px}
  table.vocab td{padding:2px 6px;line-height:1.3}
  table.vocab td.n{width:22px;color:var(--red);font-family:'Caveat',cursive;font-weight:700;font-size:16px}
  table.vocab td.w{direction:ltr;text-align:left;font-family:'Patrick Hand',cursive;font-size:15.5px;color:var(--blue);white-space:nowrap}
  table.vocab td.m{direction:rtl;text-align:right;font-size:14px}
  table.vocab td.sa{direction:ltr;text-align:left;font-family:'Patrick Hand',cursive;font-size:14px;color:#333}
  table.vocab tr:nth-child(even) td{background:#f7faff}
  .sy{color:#1b7a3a;font-weight:700} .an{color:var(--red);font-weight:700}
  .legend{direction:ltr;text-align:left;font-family:'Patrick Hand',cursive;font-size:13.5px;color:var(--grey);margin:2px 0 0}
  .passage{border:2px solid #c9b9a0;border-radius:14px 225px 14px 255px/255px 14px 225px 14px;padding:10px 16px;background:#fff;direction:ltr;text-align:left;
    font-family:'Patrick Hand',cursive;font-size:15.5px;line-height:1.62;color:#222}
  .passage .pt{font-family:'Caveat',cursive;font-weight:700;color:var(--blue);font-size:25px;text-align:center;margin:0 0 2px}
  .passage p{margin:0 0 5px;text-indent:18px} .passage p:last-child{margin-bottom:0}
  .passage .pn{font-family:'Caveat',cursive;color:var(--red);font-weight:700;margin-right:4px}
  ol.enlist.tight{line-height:1.6}
  .tf{display:inline-block;margin-left:8px;font-family:'Patrick Hand',cursive;color:var(--blue-d);white-space:nowrap}
  .ans{display:block;border-bottom:2px dotted var(--blue);height:24px;margin:0 0 3px}
  .rule-ex{direction:ltr;text-align:left;font-family:'Patrick Hand',cursive;font-size:15px;line-height:1.5;color:var(--blue);margin:3px 0 0;padding-left:4px}
  .rule-ex b{color:var(--red)}
  .box .def + .formula{margin-top:6px}
  .gtitle{font-family:'Caveat',cursive;font-weight:700;color:var(--red);font-size:24px;direction:ltr;text-align:left;margin:2px 0 0}
  .ak-row .v b{color:var(--red)}
  .ak-row .n{unicode-bidi:isolate}
'''

SQ_R = '<svg class="squiggle" viewBox="0 0 280 11"><path d="M2 6 Q 16 0 30 6 T 58 6 T 86 6 T 114 6 T 142 6 T 170 6 T 198 6 T 226 6 T 254 6 T 278 6" fill="none" stroke="#c22b1c" stroke-width="2.5" stroke-linecap="round"/></svg>'
SQ_B = SQ_R.replace('#c22b1c', '#1e4e9c')
AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
ORD_AR = {1: 'الأولى', 2: 'الثانية', 3: 'الثالثة', 4: 'الرابعة', 5: 'الخامسة', 6: 'السادسة', 7: 'السابعة', 8: 'الثامنة',
          9: 'التاسعة', 10: 'العاشرة', 11: 'الحادية عشرة', 12: 'الثانية عشرة'}


def ar_num(n):
    return str(n).translate(AR_DIGITS)


def blanks(s):
    """____ → dotted blank; (1) ____ keeps its number."""
    return re.sub(r'_{3,}', '<span class="blank"></span>', s)


def page(inner):
    holes = '<div class="holes">' + '<span></span>' * 5 + '</div>'
    return '<div class="page">\n<div class="washi"></div>\n' + holes + '\n<div class="content">\n' + inner + '\n</div>\n</div>\n'


def ptitle(txt, red=False):
    st = ' style="color:var(--red)"' if red else ''
    return '<div class="ptitle"%s>%s</div>\n%s\n' % (st, txt, SQ_R if red else SQ_B)


def sec(badge, num, title, body):
    return ('<div class="section">\n<div class="sec-head"><div class="badge %s">%s</div><div class="sec-title">%s</div></div>\n%s</div>\n'
            % (badge, num, title, body))


def q(num, title, instr_en, instr_ar, body):
    ins = '<p class="q-instr"><span class="en-line">%s</span><span class="ar-line">%s</span></p>\n' % (instr_en, instr_ar)
    return ('<div class="q">\n<div class="sec-head"><div class="badge blue">%s</div><div class="sec-title">%s</div></div>\n%s%s</div>\n'
            % (num, title, ins, body))


def foot(name, label):
    left = '<span class="nm">T. Wad Refae</span>' if name else '<span></span>'
    lic = '<span class="lic">© 2026 T. Wad Refae · <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a></span>'
    return '<div class="foot">%s%s<span>%s</span></div>\n' % (left, lic, label)


def fact(ar, en):
    return '<li>%s<span class="en-fact">%s</span></li>' % (ar, en)


def enlist(items, tight=False, start=1):
    st = '' if start == 1 else ' start="%d"' % start
    return '<ol class="enlist%s"%s>' % (' tight' if tight else '', st) + ''.join('<li>%s</li>' % blanks(x) for x in items) + '</ol>'


def write_lines(n):
    return '<span class="ans"></span>' * n


# ---------------------------------------------------------------- sections

def vocab_table(rows):
    h = '<table class="vocab"><tr><th>#</th><th>Word</th><th>المعنى</th><th>Synonym <span class="sy">=</span> / Antonym <span class="an">≠</span></th></tr>'
    for k, (w, ar, sa) in enumerate(rows, 1):
        sa = sa.replace('syn:', '<span class="sy">=</span>').replace('ant:', '<span class="an">≠</span>')
        h += '<tr><td class="n">%d</td><td class="w">%s</td><td class="m">%s</td><td class="sa">%s</td></tr>' % (k, w, ar, sa or '—')
    return h + '</table><p class="legend"><span class="sy">=</span> synonym (مرادف) &nbsp; · &nbsp; <span class="an">≠</span> antonym (ضدّ)</p>'


def passage_html(p):
    paras = ''.join('<p><span class="pn">%d</span>%s</p>' % (k, t) for k, t in enumerate(p['paras'], 1))
    return '<div class="passage"><div class="pt">%s</div>%s</div>' % (p['title'], paras)


def rule_block(g):
    """g: dict(title, def_ar, def_en, formula, facts=[(ar,en)], table=(head,[rows]) or None, examples=[str], note_ar, note_en)"""
    body = '<div class="box"><p class="def">%s<span class="en-fact">%s</span></p>' % (g['def_ar'], g['def_en'])
    if g.get('formula'):
        body += '<div class="formula">%s</div>' % g['formula']
    body += '</div>'
    if g.get('facts'):
        body += '<ul class="facts">' + ''.join(fact(a, e) for a, e in g['facts']) + '</ul>'
    if g.get('table'):
        hd, rows = g['table']
        body += '<table><tr>' + ''.join('<th>%s</th>' % x for x in hd) + '</tr>' + ''.join(
            '<tr>' + ''.join('<td class="en">%s</td>' % c for c in r) + '</tr>' for r in rows) + '</table>'
    if g.get('examples'):
        body += '<div class="rule-ex">' + '<br>'.join('✔ ' + x for x in g['examples']) + '</div>'
    return body


def render_ex(ex):
    """ex: dict(kind, title, en, ar, items, bank, para, lines)"""
    k = ex['kind']
    body = ''
    if ex.get('bank'):
        body += '<div class="wordbank"><b>بنك الكلمات · Word bank</b>%s</div>' % ' &nbsp;·&nbsp; '.join(ex['bank'])
    if k in ('list', 'choose'):
        body += enlist(ex['items'], tight=ex.get('tight', False))
    elif k == 'rewrite':
        body += '<ol class="enlist">' + ''.join('<li>%s<br><span class="writeline" style="display:block;margin:2px 0 0"></span></li>' % blanks(x) for x in ex['items']) + '</ol>'
    elif k == 'para':
        body += '<div class="para">%s</div>' % blanks(ex['para'])
    elif k == 'tf':
        body += '<ol class="enlist tight">' + ''.join('<li>%s <span class="tf">( ✔ / ✘ )</span></li>' % x for x in ex['items']) + '</ol>'
    elif k == 'questions':
        body += '<ol class="enlist tight">' + ''.join('<li>%s%s</li>' % (x, write_lines(ex.get('lines', 1))) for x in ex['items']) + '</ol>'
    return q(ex['n'], ex['title'], ex['en'], ex['ar'], body)


# ---------------------------------------------------------------- sheet

def assemble(U):
    """Turn the unit's data into pages, always in the teacher's fixed order."""
    n = [0]
    def nx():
        n[0] += 1
        return n[0]
    key = []
    # page 1 — vocabulary
    p1 = [sec('red', nx(), 'Vocabulary · مفردات الوحدة', vocab_table(U['vocab']))]
    # page 2 — fill in + passage
    f = U['fill']
    nf = nx()
    p2 = [render_ex(dict(kind='list', n=nf, title='Fill in the blanks · املأ الفراغ', en='Fill in the blanks with words from the word bank.',
                         ar='املأ/ي الفراغاتِ بكلماتٍ مناسبةٍ من بنكِ الكلمات.', bank=f['bank'], items=f['items']))]
    key.append(('تمرين %s (الفراغات):' % ar_num(nf), ' · '.join('%d %s' % (k, w) for k, w in enumerate(f['key'], 1))))
    p2.append(sec('red', nx(), 'Reading · القطعة', '<p class="q-instr"><span class="en-line">Read the passage carefully, then answer the questions.</span>'
                  '<span class="ar-line">اقرأ/ي القطعةَ بعناية، ثمَّ أجب/أجيبي عن الأسئلةِ التي تليها.</span></p>' + passage_html(U['passage'])))
    # page 3 — passage questions
    nt = nx()
    p3 = [render_ex(dict(kind='tf', n=nt, title='True or False · صح أم خطأ', en='Write ✔ for true or ✘ for false. Correct the false sentences.',
                         ar='ضع/ي ✔ للعبارةِ الصحيحة و✘ للخاطئة، ثمَّ صحّح/ي الخاطئة.', items=[t for t, _, _ in U['tf']]))]
    key.append(('تمرين %s (صح/خطأ):' % ar_num(nt), ' · '.join('%d %s' % (k, '✔' if v == 'T' else '✘ ' + c) for k, (_, v, c) in enumerate(U['tf'], 1))))
    nc = nx()
    p3.append(render_ex(dict(kind='questions', n=nc, title='Comprehension · أسئلة الفهم', en='Answer the questions from the passage.',
                             ar='أجب/أجيبي عن الأسئلةِ من القطعة.', items=[x for x, _ in U['comp']], lines=U.get('comp_lines', 1))))
    key.append(('تمرين %s (أسئلة الفهم):' % ar_num(nc), '<br>'.join('%d) %s' % (k, a) for k, (_, a) in enumerate(U['comp'], 1))))
    ns = nx()
    p3.append(render_ex(dict(kind='questions', n=ns, title='Synonyms & Antonyms · المرادف والضدّ', en='Find words in the passage that mean the same or the opposite.',
                             ar='استخرج/ي من القطعةِ كلماتٍ بمعنى الكلماتِ التالية أو بعكسِها.', items=[x for x, _ in U['synant']], lines=0)))
    key.append(('تمرين %s (المرادف والضدّ):' % ar_num(ns), ' · '.join('%d %s' % (k, a) for k, (_, a) in enumerate(U['synant'], 1))))
    # page 4 — grammar rules
    p4 = []
    for r in U['rules']:
        p4.append(sec('red', nx(), r['title'], rule_block(r)))
    p4.append('<div class="sticky"><div class="lbl">&#10022; تذكّر/ي دائمًا · Remember</div><div class="txt">%s<span class="en-fact">%s</span></div></div>' % U['summary'])
    pages = [p1, p2, p3, p4]
    titles = ['', "Let's Practise!", 'Reading Check', 'Grammar · القواعد']
    # grammar practice pages
    for gp in U['gpages']:
        blocks = []
        for ex in gp:
            ex = dict(ex, n=nx())
            blocks.append(render_ex(ex))
            key.append(('تمرين %s (%s):' % (ar_num(ex['n']), ex['key_label']), ex['key']))
        pages.append(blocks)
        titles.append('Grammar Practice')
    return pages, titles, key


def build(U):
    g, u = U['grade'], U['unit']
    name = 'g%d-u%d-review' % (g, u)
    pages, titles, key_rows = assemble(U)
    total = len(pages) + 1
    label = lambda p: 'Unit %d Review · <span dir="rtl" style="unicode-bidi:isolate">صفحة %s من %s</span>' % (u, ar_num(p), ar_num(total))
    head = ('<div class="lesson-head">\n<h1>Unit %d Review</h1>\n<p class="subtitle">مراجعة الوحدة %s — %s</p>\n%s\n'
            '<p class="levelline">%s</p>\n<div class="namedate"><span>Name: ______________</span><span>Date: ______________</span></div>\n</div>\n'
            % (u, ORD_AR[u], U['ar'], SQ_R, 'English for Palestine %d · %s' % (g, U['en'])))
    html = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Unit %d Review — %s | Grade %d | T. Wad Refae</title>\n%s\n<style>%s%s</style>\n</head>\n<body>\n'
            % (u, U['en'], g, LINK, BASE_CSS, EXTRA_CSS))
    for p, blocks in enumerate(pages, 1):
        inner = (head if p == 1 else ptitle(titles[p - 1])) + ''.join(blocks)
        html += page(inner + foot(p == 1, label(p)))
    key = '<div class="answerkey"><div class="ak-title">\U0001f511 Answer Key · مفتاح الإجابات للمعلمة</div>'
    for n, v in key_rows:
        key += '<div class="ak-row"><span class="n">%s</span> <span class="v">%s</span></div>' % (n, v)
    key += '</div>'
    html += page(ptitle('Answer Key', red=True) + key + foot(True, label(total)))
    html += '</body>\n</html>\n'
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', name + '.html', round(len(html) / 1024, 1), 'KB,', total, 'pages')


def load(mod):
    spec = importlib.util.spec_from_file_location(mod, os.path.join(SRC, mod + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.UNIT


if __name__ == '__main__':
    mods = sys.argv[1:] or sorted(f[:-3] for f in os.listdir(SRC) if re.match(r'g\d+_u\d+\.py$', f))
    for m in mods:
        build(load(m))
