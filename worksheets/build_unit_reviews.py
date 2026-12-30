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
#   (No answer key — teacher's rule, 2026-12: the review sheets carry no answer key at all.)
#
# Unit content lives in unit_reviews/g<grade>_u<unit>.py (a dict called UNIT).
# Usage:  python3 build_unit_reviews.py [g9_u1 g9_u2 ...]   (no args = all units)
# then:   node export_unit_reviews.mjs                       (HTML → A4 PDF + overflow check)
# Pages are packed in the browser (see PAGINATE_JS), so adding questions never breaks the layout.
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
  #flow{position:absolute;left:-9999px;top:0;width:210mm}
  .wtask{border:2px dashed var(--blue);border-radius:15px 225px 15px 255px/255px 15px 225px 15px;padding:6px 12px;margin:6px 0;background:#fff}
  .wtask .wt-h{font-family:'Marhey',cursive;color:var(--red);font-size:15px;direction:ltr;text-align:left}
  ol.steps{direction:ltr;text-align:left;margin:3px 0;padding-left:22px}
  ol.steps li{margin:2px 0;line-height:1.3}
  .en-step{display:block;font-family:'Patrick Hand',cursive;font-size:15px;color:var(--blue-d)}
  .ar-step{display:block;direction:rtl;text-align:left;font-size:13.5px;color:#444}
  .para.frame{font-size:15px;line-height:1.7;padding:7px 12px}
  .wlines .writeline{height:26px;margin:4px 0}
  table.mini{width:auto;margin:2px auto;font-size:14px} table.mini td,table.mini th{padding:2px 10px}
  .ak-row .n{unicode-bidi:isolate}
'''

SQ_R = '<svg class="squiggle" viewBox="0 0 280 11"><path d="M2 6 Q 16 0 30 6 T 58 6 T 86 6 T 114 6 T 142 6 T 170 6 T 198 6 T 226 6 T 254 6 T 278 6" fill="none" stroke="#c22b1c" stroke-width="2.5" stroke-linecap="round"/></svg>'
SQ_B = SQ_R.replace('#c22b1c', '#1e4e9c')
AR_DIGITS = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
ORD_AR = {1: 'الأولى', 2: 'الثانية', 3: 'الثالثة', 4: 'الرابعة', 5: 'الخامسة', 6: 'السادسة', 7: 'السابعة', 8: 'الثامنة',
          9: 'التاسعة', 10: 'العاشرة', 11: 'الحادية عشرة', 12: 'الثانية عشرة', 13: 'الثالثة عشرة',
          14: 'الرابعة عشرة', 15: 'الخامسة عشرة', 16: 'السادسة عشرة', 17: 'السابعة عشرة', 18: 'الثامنة عشرة'}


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
    elif k == 'mcq':
        body += '<ol class="enlist tight">' + ''.join('<li>%s<br><span class="choices">%s</span></li>' % (
            qq, ''.join('<span class="opt">%s) %s</span>' % ('abcd'[i], o) for i, o in enumerate(opts))) for qq, opts in ex['items']) + '</ol>'
    elif k == 'questions':
        body += '<ol class="enlist tight">' + ''.join('<li>%s%s</li>' % (x, write_lines(ex.get('lines', 1))) for x in ex['items']) + '</ol>'
    return q(ex['n'], ex['title'], ex['en'], ex['ar'], body)


# ---------------------------------------------------------------- writing

def writing_block(w, n_explain, n_task):
    """w: dict(title, goal_ar, goal_en, steps=[(en, ar)], useful=[...], frame=str or '', prompt_en, prompt_ar, lines)"""
    steps = ''.join('<li><span class="en-step">%s</span><span class="ar-step">%s</span></li>' % st for st in w['steps'])
    explain = ('<div class="box"><p class="def">%s<span class="en-fact">%s</span></p></div>'
               '<div class="wtask"><div class="wt-h">What do I need to do? · ماذا أكتب؟</div><ol class="steps">%s</ol></div>'
               % (w['goal_ar'], w['goal_en'], steps))
    if w.get('useful'):
        explain += '<div class="wordbank"><b>عباراتٌ تساعدُك · Useful language</b>%s</div>' % ' &nbsp;·&nbsp; '.join(w['useful'])
    out = sec('red', n_explain, 'Writing · الكتابة — ' + w['title'], explain)
    body = ''
    if w.get('frame'):
        body += '<div class="para frame">%s</div>' % w['frame']
    body += '<div class="wlines">' + '<div class="writeline"></div>' * w.get('lines', 12) + '</div>'
    out += q(n_task, 'Write · اكتب', w['prompt_en'], w['prompt_ar'], body)
    return out


# ---------------------------------------------------------------- sheet
# The sheet is written as a flow of blocks; a small script in the page packs
# them onto A4 pages (a block that does not fit moves whole to the next page),
# numbers the pages and puts the teacher's name on the first and last page.

PAGINATE_JS = r"""
(function(){
  function paginate(){
    var flow=document.getElementById('flow'); if(!flow) return;
    var tpl=document.getElementById('page-tpl').innerHTML, blocks=[].slice.call(flow.children), pages=[], cur=null, title='';
    function newPage(t, first){
      var w=document.createElement('div'); w.innerHTML=tpl; var pg=w.firstElementChild; document.body.insertBefore(pg, flow);
      var c=pg.querySelector('.content'), f=c.querySelector('.foot');
      if(first){ var h=document.getElementById('first-head'); c.insertBefore(h.content.cloneNode(true), f); }
      else { var d=document.createElement('div'); d.innerHTML=t; while(d.firstChild) c.insertBefore(d.firstChild, f); }
      cur={pg:pg,c:c,f:f,n:0}; pages.push(cur); return cur;
    }
    function over(p){ return p.c.scrollHeight > p.c.clientHeight + 1; }
    newPage('', true);
    blocks.forEach(function(b){
      if(b.dataset.title){ title=b.dataset.title; if(cur.n) newPage(title); }
      cur.c.insertBefore(b, cur.f); cur.n++;
      if(over(cur) && cur.n>1){ cur.c.removeChild(b); cur.n--; newPage(title); cur.c.insertBefore(b, cur.f); cur.n++; }
    });
    flow.remove();
    var total=pages.length, ar=function(n){ return String(n).replace(/[0-9]/g,function(d){ return '٠١٢٣٤٥٦٧٨٩'[d]; }); };
    pages.forEach(function(p,i){
      p.f.querySelector('.pl').innerHTML=p.f.querySelector('.pl').dataset.label+' · <span dir="rtl" style="unicode-bidi:isolate">صفحة '+ar(i+1)+' من '+ar(total)+'</span>';
      if(i===0||i===total-1) p.f.querySelector('.nmslot').innerHTML='<span class="nm">T. Wad Refae</span>';
    });
    document.body.dataset.paginated='1';
  }
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(paginate);
})();
"""


def assemble(U):
    """Blocks in the teacher's fixed order. A block with a title starts a new page with that title."""
    n = [0]
    def nx():
        n[0] += 1
        return n[0]
    B = []
    def add(html, title=None):
        B.append((html, title))
    # 1 vocabulary
    add(sec('red', nx(), 'Vocabulary · مفردات الوحدة', vocab_table(U['vocab'])))
    # 2 fill in the blanks
    f = U['fill']
    add(render_ex(dict(kind='list', n=nx(), title='Fill in the blanks · املأ الفراغ', en='Fill in the blanks with words from the word bank.',
                       ar='املأ/ي الفراغاتِ بكلماتٍ مناسبةٍ من بنكِ الكلمات.', bank=f['bank'], items=f['items'])), "Let's Practise!")
    # 3 reading
    add(sec('red', nx(), 'Reading · القطعة', '<p class="q-instr"><span class="en-line">Read the passage carefully, then answer the questions.</span>'
            '<span class="ar-line">اقرأ/ي القطعةَ بعناية، ثمَّ أجب/أجيبي عن الأسئلةِ التي تليها.</span></p>' + passage_html(U['passage'])))
    add(render_ex(dict(kind='tf', n=nx(), title='True or False · صح أم خطأ', en='Write ✔ for true or ✘ for false. Correct the false sentences.',
                       ar='ضع/ي ✔ للعبارةِ الصحيحة و✘ للخاطئة، ثمَّ صحّح/ي الخاطئة.', items=[t for t, _, _ in U['tf']])), 'Reading Check')
    if U.get('mcq'):
        add(render_ex(dict(kind='mcq', n=nx(), title='Choose · اختر', en='Choose the correct answer according to the passage.',
                           ar='اختر/ي الإجابةَ الصحيحةَ حسبَ القطعة.', items=[(x, o) for x, o, _ in U['mcq']])))
    add(render_ex(dict(kind='questions', n=nx(), title='Comprehension · أسئلة الفهم', en='Answer the questions from the passage.',
                       ar='أجب/أجيبي عن الأسئلةِ من القطعة.', items=[x for x, _ in U['comp']], lines=U.get('comp_lines', 1))))
    if U.get('ref'):
        add(render_ex(dict(kind='questions', n=nx(), title='What does it refer to? · على مَن/ماذا يعود؟',
                           en='What do the words in “ ” refer to?', ar='على مَن أو على ماذا تعودُ الكلماتُ بين علامتَي التنصيص؟',
                           items=[x for x, _ in U['ref']], lines=0)))
    add(render_ex(dict(kind='questions', n=nx(), title='Synonyms & Antonyms · المرادف والضدّ', en='Find words in the passage that mean the same or the opposite.',
                       ar='استخرج/ي من القطعةِ كلماتٍ بمعنى الكلماتِ التالية أو بعكسِها.', items=[x for x, _ in U['synant']], lines=0)))
    # 4 grammar rules
    first = True
    for r in U['rules']:
        add(sec('red', nx(), r['title'], rule_block(r)), 'Grammar · القواعد' if first else None)
        first = False
    add('<div class="sticky"><div class="lbl">&#10022; تذكّر/ي دائمًا · Remember</div><div class="txt">%s<span class="en-fact">%s</span></div></div>' % U['summary'])
    # 5 grammar practice
    first = True
    for gp in U['gpages']:
        for ex in gp:
            add(render_ex(dict(ex, n=nx())), 'Grammar Practice' if first else None)
            first = False
    # 6 writing
    if U.get('writing'):
        a_, b_ = nx(), nx()
        add(writing_block(U['writing'], a_, b_), 'Writing · الكتابة')
    return B


def build(U):
    g, u = U['grade'], U['unit']
    name = 'g%d-u%d-review' % (g, u)
    blocks = assemble(U)
    head = ('<div class="lesson-head">\n<h1>Unit %d Review</h1>\n<p class="subtitle">مراجعة الوحدة %s — %s</p>\n%s\n'
            '<p class="levelline">%s</p>\n<div class="namedate"><span>Name: ______________</span><span>Date: ______________</span></div>\n</div>\n'
            % (u, ORD_AR[u], U['ar'], SQ_R, 'English for Palestine %d · %s' % (g, U['en'])))
    lic = '<span class="lic">© 2026 T. Wad Refae · <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a></span>'
    foot_tpl = '<div class="foot"><span class="nmslot"></span>%s<span class="pl" data-label="Unit %d Review"></span></div>' % (lic, u)
    html = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Unit %d Review — %s | Grade %d | T. Wad Refae</title>\n%s\n<style>%s%s</style>\n</head>\n<body>\n'
            % (u, U['en'], g, LINK, BASE_CSS, EXTRA_CSS))
    html += '<template id="page-tpl">%s</template>\n<template id="first-head">%s</template>\n' % (page(foot_tpl), head)
    html += '<div id="flow">\n'
    for b, t in blocks:
        if t:
            b = b.replace('<div class="', '<div data-title="%s" class="' % ptitle(t, red=(t.startswith('Writing'))).replace('"', '&quot;'), 1)
        html += b
    html += '</div>\n<script>%s</script>\n</body>\n</html>\n' % PAGINATE_JS
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', name + '.html', round(len(html) / 1024, 1), 'KB,', len(blocks), 'blocks')


def load(mod):
    spec = importlib.util.spec_from_file_location(mod, os.path.join(SRC, mod + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.UNIT


if __name__ == '__main__':
    mods = sys.argv[1:] or sorted(f[:-3] for f in os.listdir(SRC) if re.match(r'g\d+_u\d+\.py$', f))
    for m in mods:
        build(load(m))
