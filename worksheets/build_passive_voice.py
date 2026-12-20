# -*- coding: utf-8 -*-
# Generator for the "Passive Voice" worksheet (present & past simple),
# matching the exact T. Wad Refae notebook design system.
import os

OUT = "/home/user/palbook-live/public/worksheets"
LINK = '<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Patrick+Hand&family=Aref+Ruqaa:wght@400;700&family=Marhey:wght@500;700&display=swap" rel="stylesheet">'

CSS = r'''
  :root{
    --paper:#ffffff; --outer:#e8e2d2;
    --rule:#cfe0f2; --margin:#f0a8a4;
    --blue:#1e4e9c; --blue-d:#173e7e; --red:#c22b1c;
    --hl-y:#fff3a1; --hl-p:#ffd9e0; --hl-g:#d8f3c9;
    --grey:#6d6a63;
  }
  *{box-sizing:border-box}
  html,body{margin:0;padding:0;background:var(--outer)}
  body{font-family:'Aref Ruqaa',serif;color:#222;direction:rtl}

  .page{
    position:relative;width:210mm;height:297mm;margin:12px auto;background:var(--paper);
    background-image:repeating-linear-gradient(to bottom,transparent 0 32px,var(--rule) 32px 33px);
    box-shadow:0 6px 22px rgba(0,0,0,.18);overflow:hidden;padding:13mm 13mm 9mm 19mm;
  }
  .page::before{content:"";position:absolute;top:0;bottom:0;right:13mm;width:2px;background:var(--margin)}
  .holes{position:absolute;left:5mm;top:0;bottom:0;width:8mm;display:flex;flex-direction:column;justify-content:space-around;align-items:center;padding:22px 0}
  .holes span{width:11px;height:11px;border-radius:50%;background:var(--outer);box-shadow:inset 0 0 0 2px #d8d1bf}
  .washi{position:absolute;top:4mm;left:50%;transform:translateX(-50%) rotate(-2deg);width:140px;height:22px;background:repeating-linear-gradient(45deg,#bcd7c4 0 10px,#a9c9b3 10px 20px);opacity:.85;border-radius:2px;box-shadow:0 2px 4px rgba(0,0,0,.12)}

  .content{position:relative;z-index:2;height:100%;display:flex;flex-direction:column}

  .lesson-head{text-align:center;margin-top:4px}
  h1{font-family:'Caveat',cursive;color:var(--blue);font-size:42px;margin:2px 0 1px;text-align:center;direction:ltr;line-height:1.05}
  .subtitle{font-family:'Marhey',cursive;text-align:center;color:var(--red);font-size:15px;margin:0 0 2px}
  .squiggle{display:block;margin:0 auto 5px;width:280px;height:11px}
  .levelline{font-family:'Caveat',cursive;color:var(--red);font-weight:700;font-size:23px;direction:ltr;margin:1px 0 4px;text-align:center}
  .namedate{display:flex;justify-content:center;gap:46px;direction:ltr;font-family:'Patrick Hand',cursive;font-size:16px;color:#333;
    border-top:1px dashed #cbb8b5;border-bottom:1px dashed #cbb8b5;padding:5px 0;margin:0 0 3px}

  .ptitle{font-family:'Caveat',cursive;color:var(--blue);font-size:30px;text-align:center;direction:ltr;margin:4px 0 1px}

  .section,.q{position:relative;margin:6px 0;break-inside:avoid;page-break-inside:avoid}
  .sec-head{display:flex;align-items:center;gap:9px;margin-bottom:4px;direction:ltr;text-align:left}
  .badge{flex:none;width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;
    font-family:'Caveat',cursive;font-weight:700;font-size:18px;color:#fff;box-shadow:0 2px 4px rgba(0,0,0,.2)}
  .badge.red{background:var(--red)} .badge.blue{background:var(--blue)}
  .sec-title{font-family:'Marhey',cursive;font-size:18px;color:var(--blue-d)}

  .box{background:#fff;border:2px solid var(--blue);padding:8px 12px;margin:5px 0;break-inside:avoid;
    border-radius:255px 15px 225px 15px/15px 225px 15px 255px}
  .box.soft{border-color:#c9b9a0;border-style:solid}
  .formula{font-family:'Patrick Hand',cursive;direction:ltr;text-align:center;font-size:18px;color:var(--red);
    border:2px dashed var(--red);padding:5px 10px;border-radius:15px 225px 15px 255px/255px 15px 225px 15px;background:#fff;margin-top:5px}
  .def{font-size:15.5px;line-height:1.54;color:#333;margin:0}
  .def .en-fact{margin-top:2px}

  .hl-y{background:var(--hl-y);padding:0 3px;border-radius:4px}
  .hl-p{background:var(--hl-p);padding:0 3px;border-radius:4px}
  .hl-g{background:var(--hl-g);padding:0 3px;border-radius:4px}
  .en{direction:ltr;text-align:left;font-family:'Patrick Hand',cursive}
  .ing{color:var(--red);font-weight:700}
  .en-fact{display:block;direction:ltr;text-align:left;font-family:'Patrick Hand',cursive;color:var(--blue-d);font-size:13px;line-height:1.25}

  ul.facts{list-style:none;margin:4px 0;padding:0}
  ul.facts li{position:relative;padding:2px 20px 3px 0;font-size:14px;line-height:1.35}
  ul.facts li::before{content:"\2605";position:absolute;right:0;color:var(--red);font-size:13px;top:4px}

  table{width:100%;border-collapse:collapse;margin:6px 0;font-size:13px;background:#fff}
  th,td{border:2px solid var(--blue);padding:3px 6px;text-align:center}
  th{background:#eaf1fb;font-family:'Marhey',cursive;color:var(--blue-d)}
  td .en{display:inline-block}

  .examples{display:flex;flex-direction:column;gap:5px;margin-top:5px}
  .ex{position:relative;border:2px dashed var(--blue);border-radius:14px;padding:10px 12px 6px;background:#fff;break-inside:avoid}
  .ex .tag{position:absolute;top:-12px;right:14px;background:var(--red);color:#fff;font-family:'Marhey',cursive;
    font-size:12px;padding:2px 10px;border-radius:10px;box-shadow:0 2px 3px rgba(0,0,0,.2)}
  .ex .flow{display:flex;align-items:center;gap:10px;flex-wrap:wrap;direction:ltr}
  .ex .base{font-family:'Patrick Hand',cursive;font-size:15px;color:#555}
  .ex .arrow{color:var(--red);font-size:19px}
  .ex .after{font-family:'Patrick Hand',cursive;font-size:16px;color:var(--blue)}

  .sticky{background:var(--hl-y);width:84%;margin:7px auto 2px;padding:9px 16px;transform:rotate(-1.5deg);
    box-shadow:2px 4px 8px rgba(0,0,0,.18);border-radius:4px 4px 10px 4px}
  .sticky .lbl{font-family:'Marhey',cursive;color:var(--red);font-size:15px;margin-bottom:3px}
  .sticky .txt{font-size:15px;line-height:1.63}

  .q-instr{margin-bottom:4px;direction:ltr;text-align:left}
  .q-instr .en-line{display:block;font-family:'Patrick Hand',cursive;color:var(--blue-d);font-size:14.5px;line-height:1.3}
  .q-instr .ar-line{display:block;direction:rtl;text-align:left;font-size:14.5px;line-height:1.35;color:#333;margin-top:1px}
  .q-instr .en{display:inline}
  ol.enlist{direction:ltr;text-align:left;font-family:'Patrick Hand',cursive;font-size:16px;line-height:1.83;padding-left:24px;margin:4px 0}
  ol.enlist li{margin-bottom:1px}
  .choices{direction:ltr;text-align:left;font-family:'Patrick Hand',cursive;font-size:15px}
  .choices .opt{display:inline-block;margin-right:15px}
  .blank{display:inline-block;min-width:82px;border-bottom:2px dotted var(--blue);margin:0 4px}
  .wordbank{border:2px dashed var(--red);border-radius:12px;padding:6px 12px;margin:6px 0;background:#fff;
    direction:ltr;text-align:center;font-family:'Patrick Hand',cursive;font-size:15px;color:var(--blue-d)}
  .wordbank b{font-family:'Marhey',cursive;color:var(--red);font-size:12px;display:block;margin-bottom:2px;direction:rtl}
  .match{display:flex;gap:20px;direction:ltr;font-family:'Patrick Hand',cursive;font-size:16px}
  .match .col{flex:1}
  .match .col .row{padding:5px 0;border-bottom:1px dotted #bbb;display:flex;justify-content:space-between}
  .writeline{border-bottom:2px dotted var(--blue);height:21px;margin:7px 0}
  .para{border:2px solid #c9b9a0;border-radius:12px;padding:11px 14px;background:#fff;direction:ltr;text-align:left;
    font-family:'Patrick Hand',cursive;font-size:16px;line-height:1.88;color:#333}

  .answerkey{border:3px double var(--red);border-radius:14px;padding:14px 18px;margin-top:8px;background:#fffdf5;break-inside:avoid}
  .answerkey .ak-title{font-family:'Marhey',cursive;color:var(--red);font-size:19px;margin-bottom:10px;text-align:center}
  .ak-row{direction:ltr;text-align:left;margin-bottom:9px;font-size:15px;line-height:1.77;color:#333}
  .ak-row .n{font-family:'Marhey',cursive;color:var(--blue);font-size:14px;direction:rtl;display:inline-block;margin-left:6px}
  .ak-row .v{font-family:'Patrick Hand',cursive}

  .foot{margin-top:auto;border-top:2px dashed #cbb8b5;padding-top:5px;display:flex;justify-content:space-between;align-items:center;
    direction:ltr;font-family:'Marhey',cursive;font-size:12px;color:var(--grey)}
  .foot .nm{font-family:'Caveat',cursive;color:var(--grey);font-size:18px}
  .foot .lic{flex:1;text-align:center;font-size:10px;padding:0 8px;white-space:nowrap;color:var(--grey)}
  .foot .lic a{color:inherit;text-decoration:none}

  @media print{
    html,body{background:#fff}
    .page{margin:0;box-shadow:none;page-break-after:always}
    .page:last-child{page-break-after:auto}
  }
  @page{size:A4;margin:0}
'''

SQ_R = '<svg class="squiggle" viewBox="0 0 280 11"><path d="M2 6 Q 16 0 30 6 T 58 6 T 86 6 T 114 6 T 142 6 T 170 6 T 198 6 T 226 6 T 254 6 T 278 6" fill="none" stroke="#c22b1c" stroke-width="2.5" stroke-linecap="round"/></svg>'
SQ_B = SQ_R.replace('#c22b1c', '#1e4e9c')

def head(title):
    return '<meta charset="utf-8">\n<title>' + title + '</title>\n' + LINK + '\n<style>' + CSS + '</style>\n'

def page(inner):
    holes = '<div class="holes">' + '<span></span>' * 5 + '</div>'
    return '<div class="page">\n<div class="washi"></div>\n' + holes + '\n<div class="content">\n' + inner + '\n</div>\n</div>\n'

def lesson_head(subtitle, level):
    return ('<div class="lesson-head">\n<h1>Passive Voice</h1>\n'
            '<p class="subtitle">' + subtitle + '</p>\n' + SQ_R + '\n'
            '<p class="levelline">' + level + '</p>\n'
            '<div class="namedate"><span>Name: ______________</span><span>Date: ______________</span></div>\n</div>\n')

def ptitle(txt, color=None):
    st = ' style="color:%s"' % color if color else ''
    sq = SQ_R if color == 'var(--red)' else SQ_B
    return '<div class="ptitle"%s>%s</div>\n%s\n' % (st, txt, sq)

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

def wl(w):
    return '<span class="writeline" style="display:inline-block;width:%s"></span>' % w

def fact(ar, en):
    return '<li>%s<span class="en-fact">%s</span></li>' % (ar, en)

def akbox(rows):
    h = '<div class="answerkey"><div class="ak-title">\U0001f511 Answer Key · مفتاح الإجابات للمعلمة</div>'
    for n, v in rows:
        h += '<div class="ak-row"><span class="n">%s</span> <span class="v">%s</span></div>' % (n, v)
    return h + '</div>'

OPEN = '<span style="direction:rtl;text-align:right;font-family:\'Aref Ruqaa\',serif">%s</span>'
docs = {}


# =========================================================================
# SHEET — Passive Voice: Present Simple & Past Simple
# =========================================================================
s = lesson_head('المبني للمجهول — Present & Past Simple Passive', 'Present & Past Simple')
s += sec('red', '1', 'Definition · التعريف',
    '<div class="box"><p class="def">في المبني للمجهول نركّز على <span class="hl-y">المفعول</span> (الذي يقع عليه الفعل) بدل الفاعل. الصيغة: <span class="en">be + past participle (V3)</span>.'
    '<span class="en-fact">The passive focuses on the object (what receives the action): be + past participle.</span></p>'
    '<div class="formula">Present: am/is/are + V<span class="ing">3</span> &nbsp;|&nbsp; Past: was/were + V<span class="ing">3</span></div></div>')
s += sec('red', '2', 'Key Facts · حقائق أساسية',
    '<ul class="facts">'
    + fact('المضارع البسيط: <span class="en">am / is / are + V3</span> (<span class="en">Olives are picked in autumn.</span>)', 'Present simple passive: am/is/are + V3.')
    + fact('الماضي البسيط: <span class="en">was / were + V3</span> (<span class="en">The house was built in 1990.</span>)', 'Past simple passive: was/were + V3.')
    + fact('نستخدمه عندما يكون الفاعل <span class="hl-g">مجهولًا أو غير مهم</span>، أو للتركيز على الحدث.', 'Used when the doer is unknown/unimportant, or to focus on the action.')
    + fact('نضيف <span class="en">by</span> + الفاعل عند الحاجة لذكره (<span class="en">… by Sara</span>).', 'Add by + the doer when we need to mention it.')
    + '</ul>'
    '<table><tr><th>Tense</th><th>Active</th><th>Passive</th></tr>'
    '<tr><td class="en">Present</td><td class="en">People grow olives.</td><td class="en">Olives are grown.</td></tr>'
    '<tr><td class="en">Past</td><td class="en">They built the school.</td><td class="en">The school was built.</td></tr></table>')
s += sec('red', '3', 'Steps · خطوات النجاح',
    '<div class="box soft"><p class="def">١) المفعول يصير في <span class="hl-p">بداية الجملة</span> &nbsp; ٢) <span class="en">be</span> حسب الزمن (is/are · was/were) &nbsp; ٣) الفعل في التصريف الثالث <span class="en">V3</span>.'
    '<span class="en-fact">1) object first &nbsp; 2) be for the tense &nbsp; 3) past participle (V3).</span></p></div>'
    '<div class="examples">'
    '<div class="ex"><span class="tag">مضارع</span><div class="flow"><span class="after">Arabic <b>is spoken</b> in Palestine.</span></div></div>'
    '<div class="ex"><span class="tag">ماضٍ</span><div class="flow"><span class="after">The letter <b>was written</b> by Sara.</span></div></div></div>')
s += sec('red', '4', 'Summary · الخلاصة',
    '<div class="sticky"><div class="lbl">&#10022; تذكّر/ي دائمًا · Remember</div>'
    '<div class="txt">Present: <span class="en">am/is/are + V3</span> · Past: <span class="en">was/were + V3</span> · (<span class="en">by</span> + الفاعل).</div></div>')
e1 = q('1', 'Recognize · تعرّف', 'Choose the correct form of be.', 'اختر/ي صيغة be الصحيحة.',
    '<ol class="enlist">'
    '<li>Rice ____ grown in Asia. <span class="choices">( is / are )</span></li>'
    '<li>The windows ____ cleaned yesterday. <span class="choices">( was / were )</span></li>'
    '<li>Arabic ____ spoken in Palestine. <span class="choices">( is / are )</span></li>'
    '<li>The cakes ____ made this morning. <span class="choices">( was / were )</span></li></ol>')
e2 = q('2', 'Multiple Choice · اختيار من متعدد', 'Choose the correct answer.', 'اختر/ي الإجابة الصحيحة.',
    '<ol class="enlist">'
    '<li>Olives ____ picked in October. <span class="choices"><span class="opt">a) is</span><span class="opt">b) are</span><span class="opt">c) am</span></span></li>'
    '<li>The bridge ____ built in 2010. <span class="choices"><span class="opt">a) was</span><span class="opt">b) were</span><span class="opt">c) is</span></span></li>'
    '<li>Coffee is ____ in Brazil. <span class="choices"><span class="opt">a) grow</span><span class="opt">b) grew</span><span class="opt">c) grown</span></span></li></ol>')
e3 = q('3', 'Fill in · إكمال الفراغ', 'Present simple passive: am/is/are + V3.', 'المبني للمجهول (مضارع): am/is/are + V3.',
    '<ol class="enlist">'
    '<li>English __________ (speak) in many countries.</li>'
    '<li>These books __________ (print) in Jordan.</li>'
    '<li>Bread __________ (bake) every morning.</li>'
    '<li>Oranges __________ (grow) in Jaffa.</li></ol>')
e4 = q('4', 'Fill in · إكمال الفراغ', 'Past simple passive: was/were + V3.', 'المبني للمجهول (ماضٍ): was/were + V3.',
    '<ol class="enlist">'
    '<li>The old city __________ (build) long ago.</li>'
    '<li>The letters __________ (send) yesterday.</li>'
    '<li>My bike __________ (steal) last week.</li>'
    '<li>The rooms __________ (clean) this morning.</li></ol>')
e5 = q('5', 'Transform · تحويل', 'Change from active to passive.', 'حوّل/ي من المبني للمعلوم إلى المجهول.',
    '<ol class="enlist">'
    '<li>People grow olives in autumn. &rarr; ' + wl('44%') + '</li>'
    '<li>They built the school in 1995. &rarr; ' + wl('44%') + '</li>'
    '<li>Farmers pick the fruit. &rarr; ' + wl('44%') + '</li></ol>')
e6 = q('6', 'Correct · تصحيح خطأ', 'Each sentence has one mistake. Correct it.', 'في كل جملة خطأ واحد. صحّح/يه.',
    '<ol class="enlist">'
    '<li>The house was build in 1980. &rarr; ' + wl('50%') + '</li>'
    '<li>Olives is picked in autumn. &rarr; ' + wl('50%') + '</li>'
    '<li>The letters was sent yesterday. &rarr; ' + wl('50%') + '</li></ol>')
e7 = q('7', 'In Context · توظيف سياقي', 'Put each verb into the present or past simple passive.', 'ضع/ي الفعل في المبني للمجهول (مضارع أو ماضٍ).',
    '<div class="para">In our village, olives (1) __________ (grow) on the hills. Every autumn the fruit '
    '(2) __________ (pick) by the whole family. Long ago, the oil (3) __________ (press) by a stone mill, '
    'but last year a new machine (4) __________ (buy). Today the oil (5) __________ (sell) in the market, '
    'and some bottles (6) __________ (send) to other towns.</div>')
e8 = q('8', 'Create · تحدٍ إبداعي', 'Write 2 passive sentences: one present and one past.', 'اكتب/ي جملتين بالمبني للمجهول: واحدة مضارع وواحدة ماضٍ.',
    '<div class="writeline"></div><div class="writeline"></div><div class="writeline"></div>')
key = akbox([
    ('تمرين ١:', 'is · were · is · were'),
    ('تمرين ٢:', 'b) are · a) was · c) grown'),
    ('تمرين ٣:', 'is spoken · are printed · is baked · are grown'),
    ('تمرين ٤:', 'was built · were sent · was stolen · were cleaned'),
    ('تمرين ٥:', 'Olives are grown in autumn. · The school was built in 1995. · The fruit is picked (by farmers).'),
    ('تمرين ٦:', 'The house was built in 1980. · Olives are picked in autumn. · The letters were sent yesterday.'),
    ('تمرين ٧:', '1 are grown · 2 is picked · 3 was pressed · 4 was bought · 5 is sold · 6 are sent'),
    ('تمرين ٨:', OPEN % 'إجابات مفتوحة (مضارع: am/is/are + V3 · ماضٍ: was/were + V3).'),
])
docs['passive-voice-1'] = head('Passive Voice — Present & Past Simple | T. Wad Refae') + \
    page(s + foot(True, 'Passive Voice · Present & Past · صفحة ١ من ٤')) + \
    page(ptitle("Let's Practice!") + e1 + e2 + e3 + e4 + foot(False, 'Passive Voice · Present & Past · صفحة ٢ من ٤')) + \
    page(ptitle("Keep Going!") + e5 + e6 + e7 + e8 + foot(False, 'Passive Voice · Present & Past · صفحة ٣ من ٤')) + \
    page(ptitle('Answer Key', 'var(--red)') + key + foot(True, 'Passive Voice · Present & Past · صفحة ٤ من ٤'))

for name, html in docs.items():
    with open(os.path.join(OUT, name + '.html'), 'w') as f:
        f.write(html)
    print('wrote', name + '.html', round(len(html) / 1024, 1), 'KB')
