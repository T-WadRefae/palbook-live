# -*- coding: utf-8 -*-
# Grade 9 · Unit 3 — Something Is Not Right (health & first aid) · unit review content
UNIT = dict(
    grade=9, unit=3, en='Something Is Not Right', ar='هناك شيءٌ ليس على ما يُرام',
    vocab=[
        ('calm down', 'يهدأ · اهدأْ', 'syn: relax · ant: panic'),
        ('collapse', 'يسقطُ مغشيًّا عليه', 'syn: faint, fall down · ant: stand up'),
        ('cover', 'يُغطّي', 'syn: wrap up · ant: uncover'),
        ('first aid kit', 'حقيبةُ الإسعافِ الأوّليّ', 'a box of things to help injured people'),
        ('ground', 'الأرض · أرضُ الملعب', 'syn: floor · ant: the air'),
        ('lie', 'يستلقي', 'syn: rest, stay down · ant: get up'),
        ('pulse', 'النبض', 'syn: heartbeat'),
        ('right', 'صحيح · على ما يُرام', 'syn: correct, all right · ant: wrong'),
        ('sweat', 'يتعرَّق · العَرَق', 'syn: perspire'),
        ('thermal blanket', 'بطّانيّةٌ تحفظُ حرارةَ الجسم', 'syn: warm blanket'),
        ('beat', 'نبضة · ينبِض', 'syn: throb · ant: stop'),
        ('chart', 'مخطَّطٌ بيانيّ', 'syn: graph, diagram'),
        ('gentle', 'لطيف · خفيف', 'syn: soft, light · ant: rough, hard'),
        ('heart', 'القلب', 'the organ that pumps blood'),
        ('injury', 'إصابة', 'syn: wound, hurt'),
        ('out of breath', 'لاهِث · مُنقطِعُ النَّفَس', 'ant: breathing easily'),
        ('rate', 'مُعدَّل (heart rate)', 'syn: speed, level'),
        ('sensible', 'عاقل · حكيم', 'syn: wise · ant: silly, foolish'),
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
        ('The opposite of “roughly, hard” (paragraph 4): ____________', 'gently'),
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
