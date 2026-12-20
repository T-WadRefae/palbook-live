# -*- coding: utf-8 -*-
# Grade 9 · Unit 2 — A Guest Is Coming · unit review content
UNIT = dict(
    grade=9, unit=2, en='A Guest Is Coming', ar='ضيفٌ قادم',
    vocab=[
        ('carpet', 'سجّادة', 'syn: rug'),
        ('curtain', 'سِتارة', ''),
        ('dining room', 'غرفةُ الطعام', ''),
        ('hall', 'الصالةُ · المدخل', ''),
        ('in time', 'في الوقتِ المناسب', 'ant: late'),
        ('put up', 'يُعلِّقُ · يُثبِّت', 'syn: hang up · ant: take down'),
        ('wardrobe', 'خِزانةُ الملابس', ''),
        ('away', 'بعيدًا · مسافِر', 'ant: at home'),
        ('continue', 'يستمرُّ · يُواصِل', 'syn: go on · ant: stop'),
        ('dry', 'جافّ · يُجفِّف', 'ant: wet'),
        ('keep out', 'يمنعُ الدخول · ابقَ خارجًا', 'syn: stay out'),
        ('relax', 'يسترخي', 'syn: rest'),
        ('special', 'خاصّ · مُميَّز', 'ant: ordinary'),
        ('wall', 'جِدار', ''),
        ('wet', 'مُبلَّل · ماطِر', 'ant: dry'),
    ],
    fill=dict(
        bank=['wardrobe', 'curtains', 'in time', 'relax', 'wet', 'special', 'continue', 'put up'],
        items=[
            'Mum hung her clothes in the new ____ in the bedroom.',
            'Please close the ____ — the sun is too bright.',
            'We finished cleaning the house just ____ — the guests arrived a minute later.',
            'After a long day at school, I like to sit in the garden and ____.',
            'Take your umbrella, or you will get ____ in the rain.',
            'Grandma made a ____ cake for my brother’s birthday.',
            'The workers stopped for lunch. They will ____ the work at two o’clock.',
            'Dad is going to ____ some pictures on the living-room wall.',
        ],
        key=['wardrobe', 'curtains', 'in time', 'relax', 'wet', 'special', 'continue', 'put up'],
    ),
    passage=dict(title='Getting Ready for Grandma', paras=[
        'Grandma is coming from Nablus to stay with the Khalil family in Ramallah. She has been planning this visit for months, '
        'and the family have been working hard since Monday to get the house ready.',
        'Mrs Khalil has already cleaned the dining room and put up new curtains in the hall. Hani has already moved the old wardrobe '
        'out of the spare room, but he still hasn’t put the new carpet down. “I’ve been looking for the right carpet for two weeks,” he says.',
        'Last year, Grandma stayed with them for a month. She loved the garden, but it rained a lot, and the house was wet and cold. '
        'This year, Mr Khalil has fixed the roof, so the walls are dry now.',
        'It is four o’clock, and Grandma’s bus arrives at six. Lina still hasn’t finished the special cake, so she is hurrying. '
        'Will they finish in time? Everybody is tired, but they are happy. “A home is a special place when the people you love are in it,” '
        'says Mrs Khalil. Tonight, they are going to relax and listen to Grandma’s stories.',
    ]),
    tf=[
        ('Grandma is coming from Hebron.', 'F', 'She is coming from Nablus.'),
        ('Mrs Khalil has already put up new curtains in the hall.', 'T', ''),
        ('Hani has put the new carpet down.', 'F', 'He still hasn’t put it down.'),
        ('Last year, the house was wet and cold.', 'T', ''),
        ('Lina has already finished the cake.', 'F', 'She still hasn’t finished it.'),
    ],
    comp=[
        ('How long has Grandma been planning this visit?', 'For months.'),
        ('What has Hani already done?', 'He has moved the old wardrobe out of the spare room.'),
        ('Why are the walls dry now?', 'Because Mr Khalil has fixed the roof.'),
        ('What are the family going to do tonight?', 'They are going to relax and listen to Grandma’s stories.'),
    ],
    synant=[
        ('A word that means “rug” (paragraph 2): ____________', 'carpet'),
        ('The opposite of “dry” (paragraph 3): ____________', 'wet'),
        ('A word that means “unusual, not ordinary” (paragraph 4): ____________', 'special'),
        ('The opposite of “late” (paragraph 4): ____________', 'in time'),
    ],
    rules=[
        dict(title='already · still … not · present perfect continuous',
             def_ar='<span class="en">already</span> في الجملةِ المثبتة: حدثٌ تمَّ <span class="hl-y">أبكرَ ممّا توقّعنا</span>، ويأتي بين <span class="en">have/has</span> والتصريفِ الثالث. '
                    '<span class="en">still … not</span> في النفي: حدثٌ <span class="hl-p">لم يحدثْ بعد</span> ونستغربُ تأخُّرَه. '
                    'والمضارعُ التامُّ المستمرّ لحدثٍ <span class="hl-g">بدأ في الماضي وما زالَ مستمرًّا</span> حتّى الآن.',
             def_en='already = earlier than expected · still … not = it hasn’t happened, and that surprises us · '
                    'present perfect continuous = an action that started in the past and is still going on.',
             formula='have/has <span class="ing">already</span> + V3 &nbsp;|&nbsp; <span class="ing">still</span> haven’t/hasn’t + V3 &nbsp;|&nbsp; have/has <span class="ing">been</span> + V-ing',
             examples=['Mum <b>has already cleaned</b> the dining room.', 'Hani <b>still hasn’t put</b> the carpet down.',
                       'They <b>have been working</b> hard since Monday.']),
        dict(title='Past Simple or Present Perfect? · for / since',
             def_ar='<span class="hl-y">الماضي البسيط</span> لحدثٍ انتهى في وقتٍ محدَّدٍ من الماضي، ومعه كلماتٌ مثل <span class="en">ago · last year · in 2020 · long ago</span>. '
                    '<span class="hl-g">المضارعُ التامّ</span> لحدثٍ يربطُ الماضي بالحاضر، ومعه <span class="en">for</span> + مدّة، و<span class="en">since</span> + نقطةُ البداية.',
             def_en='Past simple: a finished action at a stated past time. Present perfect: the past joined to now — with for (a period) or since (a starting point).',
             formula='Past: V2 (+ ago / last … / in …) &nbsp;|&nbsp; Present perfect: have/has + V3 (+ <span class="ing">for</span> / <span class="ing">since</span>)',
             table=(['Past simple', 'Present perfect'],
                    [['They <b>arrived</b> in London fifteen months <b>ago</b>.', 'They <b>have lived</b> there <b>for</b> fifteen months.'],
                     ['Grandma <b>stayed</b> with us <b>last</b> year.', 'We <b>have had</b> this carpet <b>since</b> 2019.']]),
             examples=[]),
    ],
    summary=('مبكرًا ← <span class="en">already</span> · لم يحدثْ بعد ← <span class="en">still … not</span> · ما زال مستمرًّا ← <span class="en">have been + V-ing</span> · '
             'وقتٌ منتهٍ ← الماضي البسيط · حتّى الآن ← <span class="en">have + V3 + for / since</span>',
             'Finished time → past simple · up to now → present perfect (for / since).'),
    gpages=[
        [
            dict(kind='rewrite', title='The List · القائمة', en='Look at the list. Write sentences with already (✔) or still … not (✘).',
                 ar='انظر/ي إلى القائمة، واكتب/ي جملًا بـ already للمُنجَز (✔) أو still … not لغيرِ المُنجَز (✘).',
                 items=['Mum / clean the dining room ✔', 'Hani / buy the flowers ✘', 'Dad / put up the curtains ✔', 'Lina / finish the cake ✘'],
                 key_label='القائمة', key='1 Mum has already cleaned the dining room. · 2 Hani still hasn’t bought the flowers. · '
                                          '3 Dad has already put up the curtains. · 4 Lina still hasn’t finished the cake.'),
            dict(kind='list', title='Still going on · ما زال مستمرًّا', en='Complete with the present perfect continuous: have / has been + V-ing.',
                 ar='أكمل/ي بالمضارعِ التامِّ المستمرّ.',
                 items=['We ____ (wait) for the bus for half an hour.', 'Hani ____ (paint) his room since Saturday.',
                        'It ____ (rain) all morning.', 'How long ____ you ____ (learn) English?'],
                 key_label='ما زال مستمرًّا', key='1 have been waiting · 2 has been painting · 3 has been raining · 4 have … been learning'),
        ],
        [
            dict(kind='list', title='Choose · اختر', en='Choose the correct answer.', ar='اختر/ي الإجابةَ الصحيحة.',
                 items=['The Qadiri family (arrived / have arrived) in London fifteen months ago.',
                        'They (lived / have lived) in the same house since they arrived.',
                        'I (didn’t see / haven’t seen) my cousin for two years.',
                        'Grandma (visited / has visited) us last summer.',
                        'We have had this carpet (for / since) 2019.',
                        'They have been working (for / since) three hours.'], tight=True,
                 key_label='اختر', key='1 arrived · 2 have lived · 3 haven’t seen · 4 visited · 5 since · 6 for'),
            dict(kind='list', title='Correct the verbs · صحّح الأفعال', en='Correct the verbs between brackets.',
                 ar='صحّح/ي الأفعالَ بين القوسين حسبَ القاعدة.',
                 items=['Lina (already / clean) ____ her room.', 'They (move) ____ to Ramallah two years ago.',
                        'We (live) ____ in this house since 2015.', 'Hani (still / not / finish) ____ his homework.',
                        'Mum (cook) ____ since early this morning.', '(you / ever / visit) ____ Nablus?'],
                 key_label='صحّح الأفعال', key='1 has already cleaned · 2 moved · 3 have lived · 4 still hasn’t finished · 5 has been cooking · 6 Have you ever visited'),
        ],
    ],
)

# ---- enrichment (2026-12): more reading and grammar questions + a writing task
UNIT['tf'].append(('Grandma stayed with the family for a month last year.', 'T', ''))
UNIT['mcq'] = [
    ('Where does the Khalil family live?', ['in Nablus', 'in Ramallah', 'in London'], 'b'),
    ('What has Mrs Khalil already done?', ['cleaned the dining room', 'moved the wardrobe', 'finished the cake'], 'a'),
    ('What time does Grandma’s bus arrive?', ['at four o’clock', 'at five o’clock', 'at six o’clock'], 'c'),
]
UNIT['comp'] += [
    ('What has Hani been looking for?', 'The right carpet (for two weeks).'),
    ('Why is Lina hurrying?', 'Because she still hasn’t finished the special cake.'),
]
UNIT['ref'] = [
    ('“She” in “She has been planning this visit” (paragraph 1): ____________', 'Grandma'),
    ('“he” in “he still hasn’t put the new carpet down” (paragraph 2): ____________', 'Hani'),
    ('“it” in “when the people you love are in it” (paragraph 4): ____________', 'a home'),
]
UNIT['synant'] += [
    ('The opposite of “sad” (paragraph 4): ____________', 'happy'),
    ('A word that means “rest” (paragraph 4): ____________', 'relax'),
]
UNIT['gpages'][0].insert(0, dict(kind='list', title='already or still? · already أم still؟', en='Complete with already or still.',
    ar='أكمل/ي بـ already أو still.', tight=True,
    items=['Don’t cook dinner for me. I have ____ eaten.', 'It’s ten o’clock, and Sami ____ hasn’t got up!',
           'We have ____ bought the tickets for the trip.', 'My cousin ____ hasn’t answered my email.'],
    key_label='already / still', key='1 already · 2 still · 3 already · 4 still'))
UNIT['gpages'][1].insert(1, dict(kind='list', title='for or since? · for أم since؟', en='Complete with for or since.',
    ar='أكمل/ي بـ for (مدّة) أو since (بداية).', tight=True,
    items=['I have known Lina ____ 2018.', 'They have been waiting ____ two hours.',
           'He has lived here ____ he was a child.', 'We haven’t seen Grandma ____ a long time.'],
    key_label='for / since', key='1 since · 2 for · 3 since · 4 for'))
UNIT['gpages'][1][-1]['items'] += ['Last summer, we (go) ____ to Jericho.', 'My brother (play) ____ football for three hours. He must be tired.']
UNIT['writing'] = dict(
    title='My progress report',
    goal_ar='اكتبْ تقريرًا قصيرًا عن تقدُّمِك في هذا الفصلِ الدراسيّ، مثلَ تقريرِ وليد، في ثلاثِ فقراتٍ قصيرة.',
    goal_en='Write a short report about your progress this term, like Waleed’s report, in three short paragraphs.',
    steps=[('Paragraph 1: What have you been trying to do? When did you start? How is it going?', 'الفقرةُ الأولى: ماذا تحاولُ أن تفعلَ مؤخَّرًا؟ متى بدأت؟ وكيف تسيرُ أمورُك؟ (have been + V-ing)'),
           ('Paragraph 2: What have you already done? Write two or three things.', 'الفقرةُ الثانية: ماذا أنجزتَ (already)؟ اذكرْ شيئين أو ثلاثة.'),
           ('Paragraph 3: What still haven’t you done? Write two or three things.', 'الفقرةُ الثالثة: ما الذي لم تُنجزْه بعد (still haven’t)؟ اذكرْ شيئين أو ثلاثة.')],
    useful=['I have been trying to …', 'since September', 'for three months', 'I have already …', 'I still haven’t …', 'I hope to …'],
    prompt_en='Write your report (three short paragraphs).', prompt_ar='اكتبْ تقريرَك (ثلاثُ فقراتٍ قصيرة).', lines=13)
