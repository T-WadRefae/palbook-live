# -*- coding: utf-8 -*-
# Grade 9 · Unit 3 — Something Is Not Right (health & first aid) · unit review content
UNIT = dict(
    grade=9, unit=3, en='Something Is Not Right', ar='هناك شيءٌ ليس على ما يُرام',
    vocab=[
        ('calm down', 'يهدأ · اهدأْ', 'syn: relax'),
        ('collapse', 'يسقطُ مغشيًّا عليه', 'syn: fall down'),
        ('cover', 'يُغطّي', ''),
        ('first aid kit', 'حقيبةُ الإسعافِ الأوّليّ', ''),
        ('ground', 'الأرض · أرضُ الملعب', 'syn: floor'),
        ('lie', 'يستلقي', 'ant: get up'),
        ('pulse', 'النبض', 'syn: heartbeat'),
        ('right', 'صحيح · على ما يُرام', 'syn: correct · ant: wrong'),
        ('sweat', 'يتعرَّق · العَرَق', ''),
        ('thermal blanket', 'بطّانيّةٌ تحفظُ حرارةَ الجسم', ''),
        ('beat', 'نبضة · ينبِض', ''),
        ('chart', 'مخطَّطٌ بيانيّ', 'syn: graph'),
        ('gentle', 'لطيف · خفيف', 'syn: soft'),
        ('heart', 'القلب', ''),
        ('injury', 'إصابة', ''),
        ('out of breath', 'لاهِث · مُنقطِعُ النَّفَس', ''),
        ('rate', 'مُعدَّل (heart rate)', 'syn: speed'),
        ('sensible', 'عاقل · حكيم', 'syn: wise · ant: silly'),
        ('warm up', 'يُحمّي جسمَه قبلَ الرياضة', 'ant: cool down'),
    ],
    fill=dict(
        bank=['out of breath', 'pulse', 'warm up', 'first aid kit', 'Calm down', 'sensible', 'collapse', 'injury'],
        items=[
            'After running up the stairs, I was completely ____.',
            'The nurse put two fingers on my wrist to take my ____.',
            'Always ____ for ten minutes before you play football.',
            'Our teacher keeps a ____ in the classroom for small accidents.',
            '“Don’t panic! ____ and tell me what happened,” said the doctor.',
            'It’s ____ to drink plenty of water on a hot day.',
            'The runner felt dizzy, and I was afraid he would ____.',
            'Khalid can’t play today because of a knee ____.',
        ],
        key=['out of breath', 'pulse', 'warm up', 'first aid kit', 'Calm down', 'sensible', 'collapse', 'injury'],
    ),
    passage=dict(title='First Aid on Sports Day', paras=[
        'It was the coldest morning of the year, but the school sports day went on as planned. Majed was running in the 800-metre race. '
        'He was faster than most of the other boys, but he didn’t warm up before the race, and he didn’t eat breakfast because he was too nervous.',
        'Near the end of the race, Majed suddenly stopped. He was sweating and out of breath, and then he collapsed on the ground. '
        '“Calm down, everybody!” said Mr Hassan, the sports teacher, and he ran over with the first aid kit.',
        'Mr Hassan checked Majed’s pulse. It was much faster than normal. He told Majed to lie still and covered him with a thermal blanket '
        'because the wind was too cold. After ten minutes, Majed felt better and sat up slowly.',
        'Later, the school nurse explained, “Your heart was working too hard, and you weren’t strong enough to finish without food. '
        'The most sensible thing is to eat a good breakfast and to warm up gently before a race.” Majed smiled. '
        '“Next year I’ll be more careful — and I’ll still try to be the fastest runner in the school!”',
    ]),
    tf=[
        ('It was a very hot day.', 'F', 'It was the coldest morning of the year.'),
        ('Majed was faster than most of the other boys.', 'T', ''),
        ('Majed ate a big breakfast before the race.', 'F', 'He didn’t eat breakfast because he was too nervous.'),
        ('Mr Hassan covered Majed with a thermal blanket.', 'T', ''),
        ('Majed’s pulse was slower than normal.', 'F', 'It was much faster than normal.'),
    ],
    comp=[
        ('Why didn’t Majed eat breakfast?', 'Because he was too nervous.'),
        ('What happened to Majed near the end of the race?', 'He stopped, he was sweating and out of breath, and then he collapsed.'),
        ('Why did Mr Hassan cover Majed with a thermal blanket?', 'Because the wind was too cold.'),
        ('What advice did the school nurse give?', 'To eat a good breakfast and to warm up gently before a race.'),
    ],
    synant=[
        ('A word that means “fell down suddenly” (paragraph 2): ____________', 'collapsed'),
        ('A word that means “heartbeat” (paragraph 3): ____________', 'pulse'),
        ('The opposite of “silly” (paragraph 4): ____________', 'sensible'),
        ('A word that means “softly” (paragraph 4): ____________', 'gently'),
    ],
    rules=[
        dict(title='Comparatives & Superlatives · المقارنة والتفضيل',
             def_ar='للمقارنةِ بينَ اثنين نستعملُ صيغةَ المقارنة + <span class="en">than</span>، وللأوّلِ بينَ الجميع <span class="en">the + -est / the most</span>. '
                    'الصفاتُ والظروفُ <span class="hl-y">القصيرة</span> تأخذُ <span class="en">-er / -est</span>، و<span class="hl-g">الطويلة</span> وأغلبُ الظروف <span class="en">more / most</span>. '
                    'وللتساوي نستعملُ <span class="en">as … as</span>، ولعدمِه <span class="en">not as … as</span>.',
             def_en='Short words: -er / -est · long words and -ly adverbs: more / most · equal: as … as · not equal: not as … as.',
             formula='fast → fast<span class="ing">er</span> than → the fast<span class="ing">est</span> &nbsp;|&nbsp; carefully → <span class="ing">more</span> carefully → the <span class="ing">most</span> carefully',
             table=(['Adjective / Adverb', 'Comparative', 'Superlative'],
                    [['fast', 'faster', 'the fastest'], ['healthy', 'healthier', 'the healthiest'], ['carefully', 'more carefully', 'the most carefully'],
                     ['good / well', '<b>better</b>', '<b>the best</b>'], ['bad / badly', '<b>worse</b>', '<b>the worst</b>']]),
             examples=['Majed runs <b>faster than</b> Fuad.', 'Yasser doesn’t swim <b>as well as</b> Majed.']),
        dict(title='too · (not) … enough',
             def_ar='<span class="en">too</span> + صفة/ظرف = <span class="hl-p">أكثرُ من اللازم</span> (فيه مشكلة). '
                    '<span class="en">not</span> + صفة/ظرف + <span class="en">enough</span> = <span class="hl-y">أقلُّ من اللازم</span>. '
                    'و<span class="en">enough</span> + اسم = كمّيّةٌ كافية. ويمكنُ أن نضيفَ <span class="en">for</span> + شخص، أو <span class="en">to</span> + فعل.',
             def_en='too + adj/adv = more than the right amount · not + adj/adv + enough = less than the right amount · enough + noun.',
             formula='<span class="ing">too</span> + adj/adv (+ for sb / to + verb) &nbsp;|&nbsp; (not) + adj/adv + <span class="ing">enough</span> (+ to + verb)',
             examples=['This shirt is <b>too big for</b> me.', 'He isn’t <b>strong enough to</b> lift the box.', 'We didn’t drink <b>enough water</b>.']),
    ],
    summary=('اثنان ← <span class="en">-er / more … than</span> · الجميع ← <span class="en">the -est / the most</span> · '
             'أكثرُ من اللازم ← <span class="en">too</span> · أقلُّ من اللازم ← <span class="en">not … enough</span>',
             'Two things → comparative + than · all → the superlative · too much → too · too little → not … enough.'),
    gpages=[
        [
            dict(kind='list', title='Choose · اختر', en='Choose the correct form.', ar='اختر/ي الصيغةَ الصحيحة.',
                 items=['Yasser is (taller / tallest) than Fuad.', 'Majed is the (better / best) player in the team.',
                        'Fuad runs (more slowly / slowlier) than Majed.', 'This is the (most healthy / healthiest) meal on the menu.',
                        'Yasser can’t swim as (fast / faster) as Majed.'], tight=True,
                 key_label='اختر', key='1 taller · 2 best · 3 more slowly · 4 healthiest · 5 fast'),
            dict(kind='list', title='Complete · أكمل', en='Complete with the comparative or the superlative of the words in brackets.',
                 ar='أكمل/ي بصيغةِ المقارنةِ أو التفضيلِ للكلماتِ بين القوسين.',
                 items=['My pulse is ____ (fast) after running than before.', 'Walking is ____ (good) for your heart than watching TV.',
                        'That was the ____ (bad) injury of the season.', 'Please drive ____ (carefully) — the road is wet.'],
                 key_label='أكمل', key='1 faster · 2 better · 3 worst · 4 more carefully'),
            dict(kind='rewrite', title='too or enough? · too أم enough؟', en='Join the sentences with too or enough.',
                 ar='اربط/ي الجملتين باستعمالِ الكلمةِ بين القوسين.',
                 items=['The shirt is very small. I can’t wear it. (too)', 'Sami isn’t tall. He can’t reach the shelf. (enough)',
                        'The tea is very hot. I can’t drink it. (too)'],
                 key_label='too / enough', key='1 The shirt is too small (for me) to wear. · 2 Sami isn’t tall enough to reach the shelf. · '
                                               '3 The tea is too hot (for me) to drink.'),
        ],
        [
            dict(kind='list', title='Correct the words · صحّح الكلمات', en='Correct the words between brackets.',
                 ar='صحّح/ي الكلماتِ بين القوسين حسبَ القاعدة.',
                 items=['Majed is the (fast) ____ runner in our class.', 'Today I feel (good) ____ than yesterday.',
                        'This box is (heavy) ____ for me. I can’t carry it.', 'He didn’t run (fast / enough) ____ to win the race.',
                        'Yasser speaks English (fluently) ____ than his brother.', 'Is your cold (bad) ____ today than yesterday?'],
                 key_label='صحّح الكلمات', key='1 fastest · 2 better · 3 too heavy · 4 fast enough · 5 more fluently · 6 worse'),
        ],
    ],
)

# ---- enrichment (2026-12): more reading and grammar questions + a writing task
UNIT['tf'].append(('Mr Hassan is the school nurse.', 'F', 'He is the sports teacher.'))
UNIT['mcq'] = [
    ('Which race was Majed running in?', ['the 100-metre race', 'the 400-metre race', 'the 800-metre race'], 'c'),
    ('Who ran over with the first aid kit?', ['the school nurse', 'Mr Hassan', 'Majed’s father'], 'b'),
    ('How long was it before Majed felt better?', ['two minutes', 'ten minutes', 'an hour'], 'b'),
]
UNIT['comp'] += [
    ('What did Mr Hassan check first?', 'Majed’s pulse.'),
    ('What does Majed want to be next year?', 'The fastest runner in the school.'),
]
UNIT['ref'] = [
    ('“He” in “He was faster than most of the other boys” (paragraph 1): ____________', 'Majed'),
    ('“It” in “It was much faster than normal” (paragraph 3): ____________', 'Majed’s pulse'),
    ('“you” in “you weren’t strong enough” (paragraph 4): ____________', 'Majed'),
]
UNIT['synant'] += [
    ('The opposite of “quickly” (paragraph 3): ____________', 'slowly'),
    ('The opposite of “worse” (paragraph 3): ____________', 'better'),
]
UNIT['gpages'][1].insert(0, dict(kind='rewrite', title='as … as · مثل', en='Write sentences with as … as or not as … as.',
    ar='اكتب/ي جملًا بـ as … as أو not as … as.',
    items=['Sami: 150 cm · Ali: 150 cm (tall)', 'Fuad: 100 m in 15 seconds · Majed: 100 m in 13 seconds (Fuad / run / fast)',
           'My bag: 3 kg · your bag: 5 kg (heavy)'],
    key_label='as … as', key='1 Sami is as tall as Ali. · 2 Fuad doesn’t run as fast as Majed. · 3 My bag isn’t as heavy as your bag.'))
UNIT['gpages'][1].insert(1, dict(kind='list', title='too or enough? · too أم enough؟', en='Complete with too or enough.',
    ar='أكمل/ي بـ too أو enough.', tight=True,
    items=['I can’t buy this phone. It’s ____ expensive.', 'The water isn’t warm ____ to swim in.',
           'He was ____ tired to finish the race.', 'Do we have ____ chairs for everybody?'],
    key_label='too / enough', key='1 too · 2 enough · 3 too · 4 enough'))
UNIT['gpages'][1][-1]['items'] += ['This is the (good) ____ day of my life!', 'Kate runs (slowly) ____ than Steve.']
UNIT['writing'] = dict(
    title='A report on two heart tests',
    goal_ar='اكتبْ فقرةً تقارنُ فيها بينَ نتائجِ فحصِ القلبِ لعليٍّ وسامي، معتمدًا على الجدولِ أدناه.',
    goal_en='Write a paragraph that compares the heart tests of Ali and Sami. Use the table.',
    steps=[('Write the title: Checking heart rates and fitness', 'اكتبِ العنوان.'),
           ('Start with a topic sentence: The tests on Ali and Sami produced the following information.', 'ابدأْ بجملةٍ تقدِّمُ موضوعَ الفقرة.'),
           ('Compare them before exercise, after exercise, and the time to get back to normal.', 'قارِنْ بالترتيب: قبلَ التمرين، ثمَّ بعدَه، ثمَّ المدّةُ حتّى يعودَ النبضُ طبيعيًّا.'),
           ('Finish: Who is fitter? Why?', 'اختمْ: مَن الأكثرُ لياقة؟ ولماذا؟')],
    useful=['Before exercise, …', 'After exercise, …', '… , but …', 'However, …', 'faster / slower than', 'higher / lower than', '… is fitter than …'],
    frame='<table class="mini"><tr><th></th><th>Ali</th><th>Sami</th></tr><tr><td>Heart rate before exercise</td><td>70</td><td>64</td></tr>'
          '<tr><td>Heart rate after exercise</td><td>150</td><td>128</td></tr><tr><td>Back to normal after</td><td>4 minutes</td><td>2 minutes</td></tr></table>',
    prompt_en='Write your paragraph (6–8 sentences).', prompt_ar='اكتبْ فقرتَك (6–8 جمل).', lines=8)
